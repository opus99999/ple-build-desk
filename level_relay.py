"""Passes agy's model calls on unchanged, except that a thinking budget becomes a thinking level.

agy sends `thinkingBudget: -1` for a model outside its own list, so AGY_EFFORT has no effect on it. Gemini 4 takes levels.
Runs inside the serve container; standard library only; needs no network of its own.
"""

import http.client
import http.server
import json
import threading
import urllib.error
import urllib.request

HOP = {"connection", "keep-alive", "transfer-encoding", "content-length", "host", "te", "trailer", "upgrade", "proxy-connection"}


def with_level(body: bytes, level: str) -> bytes:
  """Returns `body` with its thinking level set; anything else, or a body it cannot read, is returned as it was."""
  try:
    data = json.loads(body)
    config = data["generationConfig"]
    thinking = config["thinkingConfig"]
  except (ValueError, KeyError, TypeError):
    return body
  if not isinstance(thinking, dict) or "thinkingLevel" in thinking:
    return body
  thinking.pop("thinkingBudget", None)
  thinking["thinkingLevel"] = level
  return json.dumps(data).encode()


class NoRedirect(urllib.request.HTTPRedirectHandler):

  def redirect_request(self, *args, **kwargs):
    return None


def start(upstream: str, level: str) -> str:
  """Starts the relay on a free local port and returns its base URL."""
  opener = urllib.request.build_opener(NoRedirect)  # keeps the container's proxy settings

  class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
      pass

    def forward(self):
      self.close_connection = True
      body = self.rfile.read(int(self.headers.get("content-length") or 0))
      if self.command == "POST":
        body = with_level(body, level)
      headers = {k: v for k, v in self.headers.items() if k.lower() not in HOP}
      request = urllib.request.Request(upstream.rstrip("/") + self.path, data=body or None, headers=headers, method=self.command)
      try:
        reply = opener.open(request, timeout=2400)
      except urllib.error.HTTPError as exc:
        reply = exc  # an error reply is passed on as it came
      except (OSError, http.client.HTTPException) as exc:
        text = json.dumps({"error": {"code": 503, "message": f"relay: {exc}", "status": "UNAVAILABLE"}}).encode()
        self.send_response(503)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(text)))
        self.send_header("connection", "close")
        self.end_headers()
        self.wfile.write(text)
        return
      with reply:
        self.send_response(reply.status)
        for k, v in reply.headers.items():
          if k.lower() not in HOP:
            self.send_header(k, v)
        size = reply.headers.get("content-length")
        chunked = size is None
        self.send_header(*(("transfer-encoding", "chunked") if chunked else ("content-length", size)))
        self.send_header("connection", "close")
        self.end_headers()
        # an upstream that breaks off leaves the reply visibly unfinished: the closing chunk is not sent
        # the same goes for a model stream that closes politely before the model said it was done
        watch, tail, done = reply.status == 200 and "streamGenerateContent" in self.path, b"", False
        while part := reply.read1(65536):
          if watch and not done:
            tail = tail[-40:] + part
            done = b"finishReason" in tail or b"blockReason" in tail or b'"error"' in tail
            tail = tail[-40:]
          self.wfile.write(b"%x\r\n%s\r\n" % (len(part), part) if chunked else part)
          self.wfile.flush()
        if chunked and (done or not watch):
          self.wfile.write(b"0\r\n\r\n")

    do_GET = do_POST = forward

    def handle(self):
      try:
        super().handle()
      except (OSError, http.client.HTTPException):
        pass  # either side hung up

  server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
  server.daemon_threads = True
  threading.Thread(target=server.serve_forever, daemon=True).start()
  return f"http://127.0.0.1:{server.server_address[1]}"

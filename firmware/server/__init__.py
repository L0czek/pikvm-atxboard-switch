from .microdot import Microdot
from .hw import HwCtl
from .auth import TokenManager
from .lcd import lcd
from .config import ATX1EN, ATX2EN, KVM_SWITCH, TOKEN_FILE, BIND_IP, BIND_PORT, DEBUG

app = Microdot()
hwctl = HwCtl(atx1en=ATX1EN, atx2en=ATX2EN, kvm_switch=KVM_SWITCH)
token_manager = TokenManager(fname=TOKEN_FILE)

@app.before_request
async def authorize(request):
    if not "X-Auth-Token" in request.headers:
        return "Unauthorized", 401

    token = request.headers["X-Auth-Token"]
    if not token_manager.check(token):
        return "Unauthorized", 401

from .routes import *

def start():
    app.run(host=BIND_IP, port=BIND_PORT, debug=DEBUG)

async def async_start():
    hwctl.update_lcd()
    await app.start_server(host=BIND_IP, port=BIND_PORT, debug=DEBUG)


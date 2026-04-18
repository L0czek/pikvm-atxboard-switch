from . import app, hwctl

def report_error(e):
    return { "status": "error", "msg": str(e) }

def report_ok():
    return { "status": "OK" }

@app.post("/switch")
async def switch(request):
    try:
        await hwctl.switch()
    except Exception as e:
        return report_error(e)

    return report_ok()

@app.post("/switch/atx")
async def switch_atx(request):
    try:
        await hwctl.switch_atx()
    except Exception as e:
        return report_error(e)

    return report_ok()

@app.post("/switch/kvm")
async def switch_kvm(request):
    try:
        await hwctl.switch_kvm_switch()
    except Exception as e:
        return report_error(e)

    return report_ok()


@app.post("/atx")
async def atx_set(request):
    try:
        atx = request.json["atx"]
        await hwctl.set_atx_output(atx)
    except Exception as e:
        return report_error(e)

    return report_ok()

@app.get("/atx")
async def atx_get(request):
    return { "status": "OK", "value": hwctl.get_atx_output() }


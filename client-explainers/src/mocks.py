"""Sample-data mockups (no real debtor data) used on slides."""
HL = "background:#FFF1E2;border-bottom:3px solid #E8740C;padding:0 4px;font-weight:700"
TAG = "background:#E8EEF8;color:#0D2B4E;border-radius:6px;padding:1px 8px;font-family:monospace;font-weight:700"
CUS = "background:#FFF1E2;color:#9A4A00;border-radius:6px;padding:1px 8px;font-family:monospace;font-weight:700"

def email(custom=True):
    head = """<div style="font-family:Inter,sans-serif;color:#1d2b3a;font-size:25px;line-height:1.45;width:860px;background:#fff;border-radius:18px;border:2px solid #D5DCE6;overflow:hidden">
<div style="background:#0D2B4E;color:#fff;padding:18px 28px;font-size:22px;font-weight:700">Southwest Recovery Services &nbsp;<span style="font-weight:400;opacity:.8">| Account notice (sample)</span></div>
<div style="padding:24px 30px">"""
    if custom:
        body = f"""<p style="margin:0 0 12px"><b>Re: Your balance with Sample Family Clinic</b></p>
<p style="margin:0 0 12px">Hello Jane,</p>
<p style="margin:0 0 12px">This balance is for your visit on <span style="{HL}">May 31, 2025</span> at <span style="{HL}">Sample Surgery Center, Plano</span>, visit number <span style="{HL}">841395</span>.</p>
<p style="margin:0 0 12px">Insurance <span style="{HL}">Sample Health Plan</span> processed the claim. <span style="{HL}">$312.40</span> has been paid so far, and <b>$125.40</b> remains.</p>"""
    else:
        body = """<p style="margin:0 0 12px"><b>Re: Your balance with Sample Family Clinic</b></p>
<p style="margin:0 0 12px">Hello Jane,</p>
<p style="margin:0 0 12px">Our records show an unpaid balance of <b>$125.40</b> on your account.</p>
<p style="margin:0 0 12px;color:#8a95a3">No visit date. No location. No sign of what was already paid.</p>"""
    btn = """<div style="margin-top:18px;background:#0446F1;color:#fff;display:inline-block;padding:14px 30px;font-weight:700;border-radius:6px;font-size:22px">VIEW MY ACCOUNT</div></div></div>"""
    return head + body + btn

def template_editor():
    rows = [("Visit date", "Date of Serv", "Custom field"), ("Location", "Location Name", "Custom field"), ("Visit numbers", "All Visit Numbers", "Custom field"), ("Paid so far", "Total Payments", "Custom field")]
    tr = "".join(f'<tr><td style="padding:12px 16px">{a}</td><td style="padding:12px 16px">{b}</td><td style="padding:12px 16px;color:#5b6b7e">{c}</td></tr>' for a, b, c in rows)
    return f"""<div style="font-family:Inter,sans-serif;width:880px;background:#fff;border-radius:18px;border:2px solid #D5DCE6;overflow:hidden">
<div style="background:#0D2B4E;color:#fff;padding:16px 26px;font-size:22px;font-weight:700">Impala template (sample build)</div>
<div style="padding:22px 26px;font-size:23px;line-height:1.7;color:#1d2b3a">
Hello <span style="{TAG}">#DebtorFName#</span>, this balance with <span style="{TAG}">#ClientName#</span> is for your visit on <span style="{CUS}">visit date</span> at <span style="{CUS}">location</span>. Balance: <span style="{TAG}">#BalanceDue#</span>
<div style="margin-top:14px;font-size:19px;color:#5b6b7e"><span style="{TAG}">#Tag#</span> standard merge field &nbsp; <span style="{CUS}">custom</span> filled from your placement file</div></div>
<table style="width:100%;border-collapse:collapse;font-size:21px;color:#0D2B4E;border-top:2px solid #EEF1F6">
<tr style="background:#F4F6FA;font-weight:700"><td style="padding:12px 16px">In the notice</td><td style="padding:12px 16px">Your template column</td><td style="padding:12px 16px">Where we store it</td></tr>{tr}</table></div>"""

def flow():
    box = lambda t, s, c: f'<div style="background:{c};color:#fff;border-radius:16px;padding:22px 18px;width:250px;text-align:center"><div style="font-size:28px;font-weight:800">{t}</div><div style="font-size:19px;opacity:.9;margin-top:6px">{s}</div></div>'
    arr = '<div style="font-size:46px;color:#E8740C;font-weight:800">&rarr;</div>'
    return f"""<div style="font-family:Inter,sans-serif;display:flex;flex-direction:column;gap:26px;align-items:center">
<div style="display:flex;gap:16px;align-items:center">{box('Your file','a column in your template','#0D2B4E')}{arr}{box('Custom field','a named spot in our system','#1F4E86')}</div>
<div style="display:flex;gap:16px;align-items:center">{box('Impala template','merge fields fill it in','#1F4E86')}{arr}{box('The notice','details your customer recognizes','#E8740C')}</div></div>"""

def loop(kind):
    if kind == "paid":
        steps = [("Your customer taps", "I already paid", "#E8740C"), ("Automatically", "The request is posted to the account", "#0D2B4E"),
                 ("You get an email", "Confirm the direct payment", "#1F4E86"), ("You confirm", "Report A Direct Payment in the portal", "#1F4E86"),
                 ("We update the account", "No one is chased for money already paid", "#2E7D32")]
    else:
        steps = [("Your customer taps", "Send me my bill", "#E8740C"), ("Automatically", "A statement request goes to you", "#0D2B4E"),
                 ("You get an email", "Tied to that exact account", "#1F4E86"), ("You upload it", "Through the client portal", "#1F4E86"),
                 ("Filed and sent", "Emailed to your customer automatically", "#2E7D32")]
    rows = "".join(f'<div style="display:flex;align-items:center;gap:18px"><div style="width:46px;height:46px;border-radius:50%;background:{c};color:#fff;font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center">{i+1}</div><div style="background:#fff;border:2px solid #D5DCE6;border-left:8px solid {c};border-radius:12px;padding:12px 20px;width:700px"><div style="font-size:20px;color:#5b6b7e;font-weight:600">{a}</div><div style="font-size:30px;color:#0D2B4E;font-weight:800">{b}</div></div></div>' for i, (a, b, c) in enumerate(steps))
    return f'<div style="font-family:Inter,sans-serif;display:flex;flex-direction:column;gap:14px">{rows}</div>'

import json, re, sys, pathlib
from playwright.sync_api import sync_playwright
R = "/tmp/claude-tool-results/3c6dd979-b155-5621-9e87-6da81637dcac/"
files0 = {564: R+"toolu_014bn9hAM3ADk2VQ4K1w48jX-da30ed05.txt", 811: R+"toolu_01LGwTked9enNUURSYrAW1GF-901dfeb9.txt",
         624: R+"toolu_01GzvGE4x4FaLsrympqPJVrA-c5618b9e.txt", 698: R+"toolu_014jkYtdhQJKs8zhs48pLKFq-f608fffa.txt"}
R2="/tmp/claude-tool-results/3c6dd979-b155-5621-9e87-6da81637dcac/"
files = {942: R2+"toolu_01D4j2L9nTAucMj8GkdQEaGF-bc04e82e.txt", 919: R2+"toolu_01X7dzpkWkzg9ohK99M4FJ6h-034ea138.txt", 975: R2+"toolu_01RUf5o5zpCbrQHaUwRHWRE2-bd5b668f.txt"}
PH="data:image/svg+xml;utf8,<svg xmlns=%27http://www.w3.org/2000/svg%27 width=%27640%27 height=%27256%27><rect width=%27100%25%27 height=%27100%25%27 fill=%27%23FFE7CC%27 stroke=%27%23E8740C%27 stroke-width=%278%27/><text x=%2750%25%27 y=%2752%25%27 font-family=%27Arial%27 font-size=%2726%27 text-anchor=%27middle%27 fill=%27%239A4A00%27>Member%27s club photo (custom field)</text></svg>"
S = {"#CurrDate#":"12/23/2026","#ClientName#":"Sample Client Co.","#BalanceDue#":"425.00","#AcctNum#":"100234","#AgencyID#":"SWRS100000",
     "#DebtorFName#":"Jane","#DebtorLName#":"Sample","#DebtorLNameURL#":"Sample","#DOR#":"10/01/2026","#Department#":"Collections Department",
     "#UserName#":"Account Specialist","#UserEMail#":"CollDept@swrecovery.com","#Paylink#":"<a href='#'>[secure payment link]</a>",
     "#SDCompanyName#":"<span style='background:#FFE7CC;outline:2px solid #E8740C;padding:0 3px'>Sample Ventures LLC</span>",
     "#ClubName#":"<span style='outline:2px solid #E8740C'>Sample Hills Country Club</span>","#ClubNameUpper#":"<span style='outline:2px solid #E8740C'>SAMPLE HILLS COUNTRY CLUB</span>","#ClubImage#":PH,"#ClubHero#":"data:image/svg+xml;utf8,<svg xmlns=%27http://www.w3.org/2000/svg%27 width=%271280%27 height=%27512%27><rect width=%27100%25%27 height=%27100%25%27 fill=%27%231F4E86%27/><text x=%2798%25%27 y=%2794%25%27 font-family=%27Arial%27 font-size=%2726%27 text-anchor=%27end%27 fill=%27%23FFB877%27>member%27s club photo (custom field)</text></svg>","#ClubPanel#":"<div style='background:#FFE7CC;border:2px solid #E8740C;padding:12px'><b>Club-specific panel (custom field):</b> this member's club, contact and amenities print here.</div>","#StateSpecific#":"<i>[State-specific disclosure prints here]</i>"}
out = pathlib.Path("/home/claude/samples")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 860, "height": 900})
    for tid, f in files.items():
        d = json.load(open(f)); body = d["Body"]; subj = d["Subject"]
        for k, v in S.items(): body = body.replace(k, v); subj = subj.replace(k, re.sub("<[^>]+>", "", v))
        left = sorted(set(re.findall(r"#[A-Za-z_0-9]+#", body)))
        hdr = f"<div style='font-family:Arial;background:#0D2B4E;color:#fff;padding:12px 18px'><b>Template {tid}: {d['TemplateName']}</b><br>Subject: {subj}<br><span style='color:#FFB877'>SAMPLE DATA - not a real account</span></div>"
        pg.set_content(f"<html><body style='margin:0;background:#fff'>{hdr}<div style='padding:18px 24px'>{body}</div></body></html>"); pg.wait_for_timeout(800)
        pg.screenshot(path=str(out / f"Template_{tid}_sample.png"), full_page=True)
        print(tid, d["TemplateName"], "| unresolved:", left)
    b.close()

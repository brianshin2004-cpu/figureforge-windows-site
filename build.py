#!/usr/bin/env python3
"""Builds the FigureForge Studio for Windows sales site (static, GitHub Pages).

Edit SELLER / CONTACT / dates here, then run: python3 build.py
Pages: / (EN), /ko/ (KO), /terms/, /refund/, /privacy/ (EN + KO on one page each).
Paddle's checks need: product description, price, terms, refund policy, privacy notice,
all linked from every page. Only facts about the real app go here.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# ---- fill in before publishing --------------------------------------------------------------
SELLER = "SEUNGWON SHIN"     # must match the name on the Paddle account
CONTACT = "brianshin2004@icloud.com"               # public support address for buyers
UPDATED = "2026-12-21"
PRICE_KRW = "₩15,000"
BUY_URL = ""        # Paddle checkout link, once the account is approved
DOWNLOAD_URL = ""   # free download (GitHub Releases), once it is published
# ----------------------------------------------------------------------------------------------

CSS = """
:root{--bg:#0b0d10;--surface:#15191f;--elev:#202630;--text:#f5f7fb;--sec:#b4bdc9;--accent:#2f5fff;--link:#9ab1ff}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic",sans-serif}
a{color:var(--link)}.wrap{max-width:880px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--elev)}header .wrap{display:flex;align-items:center;gap:12px;height:64px}
header img{width:32px;height:32px;border-radius:8px}header .name{font-weight:700;flex:1}header nav a{margin-left:16px;text-decoration:none;color:var(--sec);font-size:14px}
.hero{padding:64px 0 40px;text-align:center}.hero img{width:112px;height:112px;border-radius:24px}
h1{font-size:clamp(28px,5vw,44px);line-height:1.2;margin:20px 0 12px}h2{font-size:24px;margin:48px 0 12px}h3{font-size:18px;margin:28px 0 6px}
.lead{color:var(--sec);font-size:18px;max-width:640px;margin:0 auto}
.btns{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:28px}
.btn{display:inline-block;padding:12px 22px;border-radius:10px;font-weight:600;text-decoration:none;background:var(--elev);color:var(--text)}
.btn.primary{background:var(--accent)}.btn.off{opacity:.55;pointer-events:none}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{background:var(--surface);border:1px solid var(--elev);border-radius:14px;padding:20px}.card h3{margin-top:0}
.card p,.card li{color:var(--sec);margin:0}.card ul{margin:0;padding-left:18px}
.price{font-size:40px;font-weight:700;margin:4px 0}.muted{color:var(--sec)}
.legal h2{font-size:20px;margin-top:36px}.legal p,.legal li{color:var(--sec)}.legal hr{border:0;border-top:1px solid var(--elev);margin:56px 0}
footer{border-top:1px solid var(--elev);margin-top:72px;padding:28px 0;color:var(--sec);font-size:14px}footer a{margin-right:16px}
"""


def page(path, title, desc, lang, body, alt=None):
    depth = len(Path(path).parts) - 1  # index.html -> 0, ko/index.html -> 1
    up = "../" * depth
    ko = lang == "ko"
    nav = (f'<a href="{up}">English</a><a href="{up}ko/">한국어</a>')
    foot_links = (f'<a href="{up}terms/">{"이용약관" if ko else "Terms"}</a>'
                  f'<a href="{up}refund/">{"환불정책" if ko else "Refund policy"}</a>'
                  f'<a href="{up}privacy/">{"개인정보처리방침" if ko else "Privacy"}</a>')
    contact = f'{"문의" if ko else "Contact"}: <a href="mailto:{CONTACT}">{CONTACT}</a>'
    html = f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="icon" href="{up}assets/favicon.png"><style>{CSS}</style></head>
<body><header><div class="wrap"><img src="{up}assets/icon-256.png" alt=""><span class="name">FigureForge Studio</span><nav>{nav}</nav></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap"><p>{foot_links}</p><p>{contact}<br>© 2026 {SELLER}</p></div></footer></body></html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def button(url, label, off_label, primary=False):
    cls = "btn primary" if primary else "btn"
    return f'<a class="{cls}" href="{url}">{label}</a>' if url else f'<span class="{cls} off">{off_label}</span>'


def home_en():
    body = f"""
<section class="hero"><img src="assets/icon-256.png" alt="FigureForge Studio icon">
<h1>Sculpt figures on Windows.<br>Export print-ready STL.</h1>
<p class="lead">FigureForge Studio is a 3D sculpting app for figures and characters. Start from a sphere or import an STL,
shape it with Move, Clay and Smooth brushes and masks, then export STL in millimetres for your slicer.</p>
<div class="btns">{button(DOWNLOAD_URL, "Free download (Windows 11 x64)", "Free download — coming soon")}
{button(BUY_URL, f"Buy full version — {PRICE_KRW}", "Full version — coming soon", primary=True)}</div></section>

<h2>What you get</h2>
<div class="grid">
<div class="card"><h3>Free</h3><ul><li>Sculpting with all brushes and masks</li><li>Symmetry, undo / redo, subdivision</li>
<li>Save and open editable .figureforge projects</li><li>Import STL</li><li><b>STL export free for the first 7 days</b></li></ul></div>
<div class="card"><h3>Full version</h3><p class="price">{PRICE_KRW}</p><p>One-time purchase, no subscription.
Unlocks STL export: the selected part, or every visible part at once.</p></div>
<div class="card"><h3>How the license works</h3><p>After payment you receive a license key by e-mail. Paste it into
Help &gt; Enter license key. It is checked on your PC without an internet connection and works on all your Windows PCs.</p></div>
</div>

<h2>Pricing</h2>
<p>Full version: <b>{PRICE_KRW}</b>, one-time payment. Checkout shows the price in your local currency, with any sales tax or VAT
for your country included. The free download has no time limit. STL export is included free for the first 7 days; after that it needs the full version.</p>
<p class="muted">Payments are processed by Paddle.com, our online reseller and Merchant of Record. See the
<a href="refund/">refund policy</a> (30 days, no questions asked).</p>

<h2>System requirements</h2>
<p>Windows 11, 64-bit (x64), DirectX 11 graphics. English and Korean interface. Windows 10 has not been tested yet.</p>
"""
    page("index.html", "FigureForge Studio for Windows — 3D figure sculpting with STL export",
         "Sculpt figures and characters on Windows and export print-ready STL. Free to sculpt; STL export is a one-time purchase.", "en", body)


def home_ko():
    body = f"""
<section class="hero"><img src="../assets/icon-256.png" alt="FigureForge Studio 아이콘">
<h1>Windows에서 피규어를 조형하고<br>바로 출력할 STL로 내보내세요</h1>
<p class="lead">FigureForge Studio는 피규어와 캐릭터를 만드는 3D 조형 앱입니다. 구체에서 시작하거나 STL을 가져와
Move·Clay·Smooth 브러시와 마스크로 다듬고, mm 단위 STL로 내보내 슬라이서에서 출력하세요.</p>
<div class="btns">{button(DOWNLOAD_URL, "무료 다운로드 (Windows 11 x64)", "무료 다운로드 준비 중")}
{button(BUY_URL, f"정식 버전 구매 — {PRICE_KRW}", "정식 버전 준비 중", primary=True)}</div></section>

<h2>무엇을 쓸 수 있나요</h2>
<div class="grid">
<div class="card"><h3>무료</h3><ul><li>모든 브러시와 마스크로 조형</li><li>대칭, 실행 취소·다시 실행, 서브디비전</li>
<li>편집용 .figureforge 프로젝트 저장·열기</li><li>STL 가져오기</li><li><b>처음 7일은 STL 내보내기도 무료</b></li></ul></div>
<div class="card"><h3>정식 버전</h3><p class="price">{PRICE_KRW}</p><p>한 번 결제, 구독 아님.
STL 내보내기(선택한 파츠 또는 보이는 파츠 전체)가 열립니다.</p></div>
<div class="card"><h3>라이선스 키</h3><p>결제하면 메일로 라이선스 키를 받습니다. 앱의 도움말 &gt; 라이선스 키 입력에
붙여 넣으면 됩니다. 인터넷 연결 없이 PC에서 확인되고, 본인의 모든 Windows PC에서 쓸 수 있습니다.</p></div>
</div>

<h2>가격</h2>
<p>정식 버전 <b>{PRICE_KRW}</b>, 한 번 결제입니다. 결제 화면에는 사는 나라의 통화와 세금(부가세 등)이 포함된 금액이 표시됩니다.
무료 다운로드는 기간 제한이 없습니다. STL 내보내기는 처음 7일 동안 무료로 쓸 수 있고, 그다음부터 정식 버전이 필요합니다.</p>
<p class="muted">결제는 온라인 리셀러이자 판매 대행사(Merchant of Record)인 Paddle.com이 처리합니다.
<a href="../refund/">환불정책</a>(30일 이내 이유 없이 환불)을 확인하세요.</p>

<h2>시스템 요구 사항</h2>
<p>Windows 11, 64비트(x64), DirectX 11 그래픽. 한국어·영어 화면. Windows 10은 아직 확인하지 않았습니다.</p>
"""
    page("ko/index.html", "FigureForge Studio for Windows — 피규어 3D 조형, STL 내보내기",
         "Windows에서 피규어와 캐릭터를 조형하고 출력용 STL로 내보내세요. 조형은 무료, STL 내보내기는 한 번 결제.", "ko", body)


def terms():
    body = f"""<div class="legal">
<h1>Terms of Service</h1><p class="muted">Last updated {UPDATED}</p>
<p>These terms apply to FigureForge Studio for Windows ("the app") and the full-version license sold on this site by {SELLER} ("we").</p>
<h2>1. Purchases</h2>
<p>Our order process is conducted by our online reseller Paddle.com. Paddle.com is the Merchant of Record for all our orders.
Paddle provides all customer service inquiries and handles returns. Paddle's buyer terms apply to the payment.</p>
<h2>2. What the license gives you</h2>
<ul><li>The full version is a one-time purchase of {PRICE_KRW} (shown in your local currency at checkout). It unlocks STL export in the app.</li>
<li>One license is for one person. You may use it on all Windows PCs that you personally use, for personal or commercial work.</li>
<li>You may not share, sell or publish your license key. Keys that are shared publicly or refunded may be blocked in later versions.</li>
<li>Models you make with the app, and the STL files you export, belong to you.</li></ul>
<h2>3. The free version and the trial</h2><p>The app can be downloaded and used for sculpting and saving projects without payment and without a time limit.
STL export is free for 7 days from the first start on a PC; after that it requires the full version.</p>
<h2>4. Updates and support</h2><p>Your key keeps working with updates of FigureForge Studio for Windows version 1.x. Questions: {CONTACT}.</p>
<h2>5. No warranty</h2><p>The app is provided as is. Check exported models in your slicer before printing. To the extent permitted by law,
we are not liable for indirect damages or failed prints. Nothing here limits rights you have under consumer law in your country.</p>
<h2>6. Changes</h2><p>We may update these terms; the date above shows the latest version. Terms in force when you bought apply to that purchase.</p>
<hr>
<h1>이용약관</h1><p class="muted">최종 수정 {UPDATED}</p>
<p>이 약관은 {SELLER}(이하 "판매자")가 이 사이트에서 판매하는 FigureForge Studio for Windows(이하 "앱")와 정식 버전 라이선스에 적용됩니다.</p>
<h2>1. 구매</h2><p>주문 절차는 온라인 리셀러 Paddle.com이 진행하며, Paddle.com이 모든 주문의 판매 대행사(Merchant of Record)입니다.
결제 관련 문의와 반품은 Paddle이 처리하며, 결제에는 Paddle의 구매자 약관이 적용됩니다.</p>
<h2>2. 라이선스로 쓸 수 있는 것</h2>
<ul><li>정식 버전은 {PRICE_KRW} 한 번 결제(결제 화면에서 현지 통화로 표시)이며, 앱의 STL 내보내기를 엽니다.</li>
<li>라이선스 하나는 한 사람용입니다. 본인이 쓰는 모든 Windows PC에서 개인·상업 작업에 쓸 수 있습니다.</li>
<li>라이선스 키를 공유·판매·공개하면 안 됩니다. 공개적으로 퍼진 키나 환불된 키는 이후 버전에서 막힐 수 있습니다.</li>
<li>앱으로 만든 모델과 내보낸 STL 파일의 권리는 사용자에게 있습니다.</li></ul>
<h2>3. 무료 버전과 체험 기간</h2><p>앱은 결제 없이 기간 제한 없이 내려받아 조형과 프로젝트 저장에 쓸 수 있습니다. STL 내보내기는 PC에서 처음 실행한 때부터 7일 동안 무료이며, 그다음에는 정식 버전이 필요합니다.</p>
<h2>4. 업데이트와 문의</h2><p>키는 FigureForge Studio for Windows 1.x 업데이트에서도 계속 쓸 수 있습니다. 문의: {CONTACT}</p>
<h2>5. 보증의 한계</h2><p>앱은 있는 그대로 제공됩니다. 출력 전에 내보낸 모델을 슬라이서에서 확인하세요. 법이 허용하는 범위에서 간접 손해나 출력 실패에 대해
책임지지 않습니다. 이 조항은 사용자 나라의 소비자 법에 따른 권리를 제한하지 않습니다.</p>
<h2>6. 변경</h2><p>약관은 바뀔 수 있으며 위 날짜가 최신 버전입니다. 구매 시점의 약관이 그 구매에 적용됩니다.</p>
</div>"""
    page("terms/index.html", "Terms of Service — FigureForge Studio for Windows", "Terms of service for FigureForge Studio for Windows.", "en", body)


def refund():
    body = f"""<div class="legal">
<h1>Refund Policy</h1><p class="muted">Last updated {UPDATED}</p>
<p>If you are not happy with FigureForge Studio for Windows, you can get a full refund within <b>30 days</b> of purchase, no questions asked.</p>
<p>Purchases are processed by Paddle.com, our Merchant of Record. To request a refund, reply to your Paddle receipt e-mail, use the link
in that e-mail, or contact Paddle at <a href="https://paddle.net">paddle.net</a>. You can also write to us at {CONTACT} and we will help.</p>
<p>After a refund the license key is deactivated and may stop working in later versions of the app.
Your projects and the free version keep working.</p>
<hr>
<h1>환불정책</h1><p class="muted">최종 수정 {UPDATED}</p>
<p>FigureForge Studio for Windows가 마음에 들지 않으면 구매 후 <b>30일 이내</b>에 이유를 묻지 않고 전액 환불해 드립니다.</p>
<p>결제는 판매 대행사(Merchant of Record)인 Paddle.com이 처리합니다. Paddle 영수증 메일에 답장하거나, 메일 안의 링크 또는
<a href="https://paddle.net">paddle.net</a>에서 환불을 요청하세요. {CONTACT}로 연락하셔도 도와드립니다.</p>
<p>환불 후에는 라이선스 키가 해지되며 이후 버전에서 작동하지 않을 수 있습니다. 프로젝트 파일과 무료 기능은 그대로 쓸 수 있습니다.</p>
</div>"""
    page("refund/index.html", "Refund Policy — FigureForge Studio for Windows", "30-day refund policy for FigureForge Studio for Windows.", "en", body)


def privacy():
    body = f"""<div class="legal">
<h1>Privacy Notice</h1><p class="muted">Last updated {UPDATED}</p>
<p>This notice explains what personal data {SELLER} ("we") handles for FigureForge Studio for Windows.</p>
<h2>The app</h2><p>The app does not collect analytics, does not track you, and does not need an internet connection.
Your projects, settings, license key and the start date of the 7-day trial are stored only on your PC (in %APPDATA%\\FigureForgeStudio and the Windows registry).</p>
<h2>Purchases</h2><p>Paddle.com, our Merchant of Record, processes your payment and handles your payment details under its own
privacy policy (<a href="https://www.paddle.com/legal/privacy">paddle.com/legal/privacy</a>). We never see your card details.
Paddle shares with us your name, e-mail address, country and order details so that we can send your license key,
answer support requests and handle refunds. Your name is written into your license key.</p>
<h2>How long we keep it</h2><p>We keep order and license records for as long as needed to support your license and as required by tax law.</p>
<h2>Your rights</h2><p>You can ask for a copy of your data, a correction, or deletion where the law allows, by writing to {CONTACT}.</p>
<h2>This website</h2><p>This site is hosted on GitHub Pages. It uses no cookies and no analytics of its own.
GitHub may log technical data such as IP addresses for security (<a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>).</p>
<hr>
<h1>개인정보처리방침</h1><p class="muted">최종 수정 {UPDATED}</p>
<p>이 방침은 {SELLER}(이하 "판매자")가 FigureForge Studio for Windows와 관련해 처리하는 개인정보를 설명합니다.</p>
<h2>앱</h2><p>앱은 사용 통계를 모으지 않고, 사용자를 추적하지 않으며, 인터넷 연결이 필요 없습니다. 프로젝트·설정·라이선스 키와 7일 체험 시작일은
사용자 PC(%APPDATA%\\FigureForgeStudio와 Windows 레지스트리)에만 저장됩니다.</p>
<h2>구매</h2><p>결제는 판매 대행사 Paddle.com이 자체 개인정보처리방침
(<a href="https://www.paddle.com/legal/privacy">paddle.com/legal/privacy</a>)에 따라 처리하며, 판매자는 카드 정보를 보지 않습니다.
라이선스 키 발송, 문의 응대, 환불 처리를 위해 Paddle이 이름·이메일·국가·주문 정보를 판매자에게 전달합니다. 이름은 라이선스 키에 기록됩니다.</p>
<h2>보관 기간</h2><p>주문·라이선스 기록은 라이선스 지원에 필요한 기간과 세법이 정한 기간 동안 보관합니다.</p>
<h2>이용자의 권리</h2><p>{CONTACT}로 요청하면 법이 허용하는 범위에서 내 정보의 열람·정정·삭제를 요청할 수 있습니다.</p>
<h2>이 웹사이트</h2><p>이 사이트는 GitHub Pages에서 호스팅되며 자체 쿠키나 분석 도구를 쓰지 않습니다. GitHub은 보안을 위해 IP 주소 같은
기술 정보를 기록할 수 있습니다.</p>
</div>"""
    page("privacy/index.html", "Privacy Notice — FigureForge Studio for Windows", "Privacy notice for FigureForge Studio for Windows.", "en", body)


if __name__ == "__main__":
    home_en(); home_ko(); terms(); refund(); privacy()
    (ROOT / ".nojekyll").write_text("")
    print("built:", ", ".join(str(p.relative_to(ROOT)) for p in sorted(ROOT.rglob("index.html"))))

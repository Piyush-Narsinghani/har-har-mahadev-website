#!/usr/bin/env python3
"""Builds the Har Har Mahadev Tours & Travels website into /home/claude/site.

Only details supplied by the owner or stated in the content document are used.
Anything unverified (GSTIN, legal entity, business hours, fares) is left out.
"""
import os

OUT = "/home/claude/site"
PHONE_DISPLAY = "+91 82787 78923"
PHONE_TEL = "+918278778923"
WA_NUMBER = "918278778923"
EMAIL = "harharmahadev05@gmail.com"
IG_URL = "https://www.instagram.com/harharmahadevtravels05/"
FB_URL = "https://www.facebook.com/profile.php?id=61597252114416"
ADDRESS = ("Har Har Mahadev Travels, 12/02 Near Old Bus Stand, "
           "Landmark: Shimla – Kalkaji Railway Station, Shimla, Himachal Pradesh 171001, India")
MAPS_URL = ("https://www.google.com/maps/search/?api=1&query="
            "Har+Har+Mahadev+Travels+Near+Old+Bus+Stand+Shimla+Himachal+Pradesh+171001")

CSS = """
:root{--navy:#17365D;--navy2:#0F6B78;--saffron:#f5a623;--cream:#fff8ee;--ink:#1d2733;--muted:#5b6777;--line:#e3e8ef}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);line-height:1.6;background:#fff}
img{max-width:100%;display:block}
a{color:var(--navy2)}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header{background:var(--navy);color:#fff;position:sticky;top:0;z-index:10;box-shadow:0 2px 10px rgba(0,0,0,.15)}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 0;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;color:#fff;text-decoration:none}
.brand img{height:54px;width:54px;border-radius:50%;background:#fff;object-fit:cover}
.brand b{display:block;font-size:17px;letter-spacing:.3px}
.brand small{color:#cfe0f3;font-size:12px}
nav{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:4px 14px}
nav a{color:#fff;text-decoration:none;font-size:15px;padding:4px 0;display:inline-block;white-space:nowrap}
.tw{overflow-x:auto;max-width:100%}
nav a:hover,nav a.active{color:var(--saffron)}
.strip{background:var(--saffron);color:var(--navy);font-size:14px;padding:7px 0;text-align:center;font-weight:600}
.strip a{color:var(--navy)}
.hero{background:linear-gradient(rgba(23,54,93,.72),rgba(23,54,93,.72)),url(assets/1.jpeg) center 35%/cover;color:#fff;padding:96px 0;text-align:center}
.hero h1{color:#fff;font-size:42px;margin:0 0 12px}
.hero p{font-size:19px;max-width:700px;margin:0 auto 26px;color:#e7f0fa}
.page-hero{background:var(--navy);color:#fff;padding:52px 0;text-align:center}
.page-hero h1{color:#fff;margin:0 0 6px;font-size:36px}
.page-hero p{margin:0;color:#cfe0f3}
.btn{display:inline-block;background:var(--saffron);color:var(--navy);font-weight:700;text-decoration:none;padding:12px 22px;border-radius:8px;margin:6px;border:0;cursor:pointer;font-size:16px}
.btn.alt{background:transparent;color:#fff;border:2px solid #fff}
.btn.wa{background:#25d366;color:#fff}
section{padding:56px 0}
section.alt{background:var(--cream)}
h1,h2,h3{color:var(--navy);line-height:1.25}
h2{font-size:30px;margin:0 0 14px}
h3{font-size:19px;margin:0 0 8px}
p{margin:0 0 14px}
.lead{font-size:18px;color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px;box-shadow:0 2px 8px rgba(23,54,93,.05)}
.card img{width:100%;height:190px;object-fit:cover;border-radius:8px;margin-bottom:14px}
.tag{display:inline-block;background:var(--cream);color:var(--navy);border:1px solid #f0d9a8;border-radius:20px;font-size:13px;padding:2px 10px;margin:2px 4px 2px 0}
.split{display:grid;grid-template-columns:1fr 1fr;gap:36px;align-items:center}
.split img{border-radius:14px;box-shadow:0 6px 20px rgba(23,54,93,.15)}
ul.check{list-style:none;padding:0;margin:0}
ul.check li{padding:6px 0 6px 28px;position:relative}
ul.check li:before{content:"✓";position:absolute;left:0;color:var(--saffron);font-weight:800}
ol.steps{padding-left:22px}
ol.steps li{margin-bottom:10px}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 2px 8px rgba(23,54,93,.05);font-size:15px}
th,td{text-align:left;padding:12px 14px;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--navy);color:#fff}
form.booking{background:#fff;border:1px solid var(--line);border-radius:14px;padding:26px;box-shadow:0 4px 16px rgba(23,54,93,.07)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
label{display:block;font-size:14px;font-weight:600;color:var(--navy);margin-bottom:4px}
input,select,textarea{width:100%;padding:10px 12px;border:1px solid #c9d3df;border-radius:8px;font:inherit;margin-bottom:12px;background:#fff}
textarea{min-height:80px}
.note{background:#fff7e6;border-left:4px solid var(--saffron);padding:12px 16px;border-radius:6px;font-size:15px}
details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 18px;margin-bottom:10px}
details summary{cursor:pointer;font-weight:700;color:var(--navy)}
details p{margin:10px 0 0}
.policy h3{margin-top:26px}
footer{background:var(--navy);color:#cfe0f3;padding:40px 0 22px;font-size:15px}
footer a{color:#fff}
footer h4{color:#fff;margin:0 0 8px}
.fgrid{display:grid;grid-template-columns:2fr 1fr 1fr;gap:28px}
.copy{border-top:1px solid #244b72;margin-top:24px;padding-top:14px;font-size:13px;text-align:center}
.cta-bar{display:none}
@media(max-width:800px){
 .split,.fgrid,.row{grid-template-columns:1fr}
 .hero h1{font-size:30px}.page-hero h1{font-size:28px}
 nav{justify-content:center;gap:4px 12px}
 nav a{font-size:14px}
 .top{justify-content:center}
 .strip{font-size:13px;line-height:1.7}
 .strip .em{display:none}
 .strip a[href^="tel:"]{display:inline-block;padding:6px 4px}
 .card img{height:150px}
 .cta-bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;gap:8px;padding:8px 10px;background:#fff;box-shadow:0 -2px 10px rgba(23,54,93,.15)}
 body{padding-bottom:64px}
}
.cta-bar a{flex:1;text-align:center;padding:12px 8px;min-height:44px;border-radius:8px;font-weight:700;text-decoration:none;color:#fff;font-size:16px;display:flex;align-items:center;justify-content:center}
"""

NAV = [
    ("index.html", "Home"),
    ("about.html", "About Us"),
    ("fleet.html", "Our Fleet"),
    ("services.html", "Services"),
    ("tours.html", "Tour Packages"),
    ("booking.html", "How Booking Works"),
    ("faq.html", "FAQs"),
    ("contact.html", "Contact Us"),
    ("policies.html", "Policies"),
]


def header(active):
    links = "".join(
        f'<a href="{href}"{" class=active" if href == active else ""}>{label}</a>'
        for href, label in NAV
    )
    return f"""
<div class="strip">Call / WhatsApp <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><span class="em"> &nbsp;|&nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></span> &nbsp;|&nbsp; Serving all of India on selected routes</div>
<header><div class="wrap top">
  <a class="brand" href="index.html"><img src="assets/logo.jpeg" alt="Har Har Mahadev Tours and Travels logo">
    <span><b>Har Har Mahadev</b><small>Tours &amp; Travels</small></span></a>
  <nav>{links}</nav>
</div></header>"""


def footer():
    return f"""
<footer><div class="wrap">
 <div class="fgrid">
  <div>
   <h4>Har Har Mahadev Tours &amp; Travels</h4>
   <p>Owned and managed by Honey Rajput.<br>{ADDRESS}</p>
   <p>Call / WhatsApp: <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
   <p>Open 24/7<br>Instagram: <a href="{IG_URL}">harharmahadevtravels05</a><br>Facebook: <a href="{FB_URL}">Har Har Mahadev Travels</a></p>
  </div>
  <div>
   <h4>Services</h4>
   <p>Local Taxi • Outstation Cabs • Airport Transfers • Sightseeing • Pilgrimage Tours • Tempo Traveller</p>
  </div>
  <div>
   <h4>Quick links</h4>
   <p><a href="fleet.html">Fleet</a> · <a href="tours.html">Tour Packages</a> · <a href="faq.html">FAQs</a><br>
   <a href="policies.html#terms">Terms &amp; Conditions</a> · <a href="policies.html#cancellation">Cancellation &amp; Refund</a> · <a href="policies.html#privacy">Privacy Policy</a></p>
  </div>
 </div>
 <p style="margin-top:18px;font-size:14px"><em>Vehicle and route availability is subject to confirmation, valid permits, applicable laws, road conditions and local restrictions.</em></p>
 <div class="copy">© 2026 Har Har Mahadev Tours &amp; Travels. All rights reserved.</div>
</div></footer>
<script>
function sendWhatsApp(e){{
  e.preventDefault();
  const f=e.target, v=n=>(f.elements[n]?f.elements[n].value.trim():"");
  const msg=[
    "*New trip enquiry – Har Har Mahadev Tours & Travels*",
    "Name: "+v("name"),
    "Mobile: "+v("mobile"),
    "Email: "+v("email"),
    "Pickup: "+v("pickup"),
    "Destination / stops: "+v("drop"),
    "Date: "+v("date")+"  Time: "+v("time"),
    "Trip type: "+v("trip"),
    "Adults: "+v("adults")+"  Children: "+v("children"),
    "Luggage: "+v("luggage"),
    "Preferred vehicle: "+v("vehicle"),
    "Special requirements: "+v("requirements"),
    "Flight/train details: "+v("flight")
  ].join("\\n");
  window.open("https://wa.me/{WA_NUMBER}?text="+encodeURIComponent(msg),"_blank");
}}
</script>
</body></html>"""


def page(filename, title, desc, active, body):
    html = f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/logo.jpeg">
<style>{CSS}</style>
</head><body>
{header(filename)}
{body}
{footer()}"""
    bar = ('<div class="cta-bar"><a href="tel:' + PHONE_TEL + '" style="background:var(--navy)">Call now</a>'
           '<a href="https://wa.me/' + WA_NUMBER + '" style="background:#25d366">WhatsApp</a></div>')
    html = html.replace("</body>", bar + "</body>")
    html = html.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    with open(os.path.join(OUT, filename), "w", encoding="utf-8") as fh:
        fh.write(html)


def booking_form(vehicle_options):
    opts = "".join(f"<option>{v}</option>" for v in vehicle_options)
    return f"""
<form class="booking" onsubmit="sendWhatsApp(event)">
 <h3>Request a quote</h3>
 <p style="font-size:14px;color:var(--muted)">Fill in your trip details. Your request opens in WhatsApp so our team can reply with a written quote.</p>
 <div class="row">
  <div><label for="name">Full name *</label><input id="name" name="name" required></div>
  <div><label for="mobile">Mobile / WhatsApp *</label><input id="mobile" name="mobile" type="tel" required></div>
 </div>
 <label for="email">Email (optional)</label><input id="email" name="email" type="email">
 <div class="row">
  <div><label for="pickup">Pickup address / landmark *</label><input id="pickup" name="pickup" required></div>
  <div><label for="drop">Destination &amp; stops *</label><input id="drop" name="drop" required></div>
 </div>
 <div class="row">
  <div><label for="date">Pickup date *</label><input id="date" name="date" type="date" required></div>
  <div><label for="time">Pickup time *</label><input id="time" name="time" type="time" required></div>
 </div>
 <div class="row">
  <div><label for="trip">Trip type *</label><select id="trip" name="trip">
   <option>Local (within city)</option><option>Outstation one-way</option><option>Outstation round trip</option>
   <option>Multi-day tour</option><option>Airport / railway transfer</option><option>Group travel</option><option>Pilgrimage</option><option>Corporate / event</option></select></div>
  <div><label for="vehicle">Preferred vehicle</label><select id="vehicle" name="vehicle"><option>Any suitable vehicle</option>{opts}</select></div>
 </div>
 <div class="row">
  <div><label for="adults">Adults</label><input id="adults" name="adults" type="number" min="1" value="1"></div>
  <div><label for="children">Children</label><input id="children" name="children" type="number" min="0" value="0"></div>
 </div>
 <label for="luggage">Luggage (count and approximate size)</label><input id="luggage" name="luggage">
 <label for="flight">Flight / train details (if relevant)</label><input id="flight" name="flight">
 <label for="requirements">Special requirements (child seat, senior assistance, accessibility, extra luggage)</label><textarea id="requirements" name="requirements"></textarea>
 <label style="font-weight:400"><input type="checkbox" required style="width:auto;margin-right:6px"> I agree to be contacted about this enquiry and have read the <a href="policies.html#privacy">Privacy Policy</a>.</label>
 <button class="btn" type="submit" style="margin-top:8px">Send enquiry on WhatsApp</button>
 <a class="btn alt" href="tel:{PHONE_TEL}" style="color:var(--navy);border-color:var(--navy)">Call instead</a>
</form>"""


FLEET = [
    # name, category, indicative seating, best for, image
    ("Wagon R", "Hatchback", "4 passengers + driver", "Budget city rides and light luggage.", "assets/2.jpeg"),
    ("Swift Dzire", "Compact sedan", "4 passengers + driver", "Airport transfers, city use and short trips.", "assets/2.jpeg"),
    ("Ertiga", "MPV", "6–7 passengers + driver", "Families and longer journeys with more luggage.", "assets/1.jpeg"),
    ("Toyota Innova", "MPV", "6–7 passengers + driver", "Family holidays, outstation trips and extra luggage.", "assets/1.jpeg"),
    ("Toyota Innova Crysta", "MPV", "Confirmed at booking", "Family holidays, outstation trips and extra luggage.", "assets/1.jpeg"),
    ("Toyota Innova Hycross", "MPV", "Confirmed at booking", "Comfortable long-distance family travel.", "assets/1.jpeg"),
    ("Thar", "SUV", "4 passengers + driver", "Hill roads and adventurous mountain trips.", "assets/2.jpeg"),
    ("Mahindra Bolero", "Utility SUV", "7 passengers + driver (approx.)", "Rugged, roomy rides for groups and rough roads.", "assets/owner_with_car.jpeg"),
    ("Maruti Jimny", "Compact SUV", "Confirmed at booking", "Hill roads and adventurous mountain trips.", "assets/2.jpeg"),
    ("Mahindra Scorpio", "SUV", "Confirmed at booking", "Rugged SUV travel for groups and rough roads.", "assets/2.jpeg"),
    ("Maruti Van", "Van", "Confirmed at booking", "Small group and luggage-heavy trips.", "assets/1.jpeg"),
    ("Tempo Traveller", "Group vehicle", "Confirmed at booking", "Family and group tours; layout and luggage vary.", "assets/1.jpeg"),
]


def build():
    os.makedirs(OUT, exist_ok=True)
    vehicle_names = [f[0] for f in FLEET]

    # ---------- HOME ----------
    fleet_cards = "".join(
        f'<div class="card"><img src="{img}" alt="{name} in the hills"><h3>{name}</h3>'
        f'<span class="tag">{cat}</span><p style="margin-top:8px">{best}</p></div>'
        for name, cat, _, best, img in FLEET[:4]
    )
    services_preview = [
        ("Local / within-city rentals", "Point-to-point rides, hourly packages and full-day local use, as quoted."),
        ("Outstation one-way & round trip", "Intercity travel and multi-day journeys with agreed kilometres, halts and driver arrangements."),
        ("Airport & railway transfers", "Pickup and drop coordinated with your flight or train details."),
        ("Pilgrimage & sightseeing", "Temple circuits, hill-station visits, heritage routes and custom itineraries."),
        ("Corporate & group travel", "Employee movement, events, weddings and tempo travellers."),
        ("Custom tour packages", "Multi-destination trips with itinerary, vehicle and inclusions confirmed in writing."),
    ]
    svc_cards = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in services_preview)
    home = f"""
<section class="hero" style="padding:90px 0">
 <div class="wrap">
  <h1>Your Journey, Our Responsibility</h1>
  <p>Cars, SUVs and tempo travellers for local, outstation, airport, pilgrimage and group travel. Safe rides. Memorable journeys.</p>
  <a class="btn" href="booking.html">Get a Quote</a>
  <a class="btn alt" href="booking.html">Book a Cab</a>
  <a class="btn wa" href="https://wa.me/{WA_NUMBER}" target="_blank" rel="noopener">WhatsApp Us</a>
 </div>
</section>
<section class="alt">
 <div class="wrap" style="max-width:860px">
  <h2>Quick booking</h2>
  <p class="lead">Share your trip details. Your request opens in WhatsApp so our team can reply with a written quote.</p>
  <form class="booking" onsubmit="sendWhatsApp(event)">
   <div class="row">
    <div><label for="q-name">Full name *</label><input id="q-name" name="name" required></div>
    <div><label for="q-mobile">Mobile / WhatsApp *</label><input id="q-mobile" name="mobile" type="tel" required></div>
   </div>
   <div class="row">
    <div><label for="q-pickup">Pickup address / landmark *</label><input id="q-pickup" name="pickup" required></div>
    <div><label for="q-drop">Destination *</label><input id="q-drop" name="drop" required></div>
   </div>
   <div class="row">
    <div><label for="q-date">Pickup date *</label><input id="q-date" name="date" type="date" required></div>
    <div><label for="q-time">Pickup time *</label><input id="q-time" name="time" type="time" required></div>
   </div>
   <div class="row">
    <div><label for="q-trip">Trip type *</label><select id="q-trip" name="trip"><option>Local (within city)</option><option>Outstation one-way</option><option>Outstation round trip</option><option>Multi-day tour</option><option>Airport / railway transfer</option><option>Group travel</option><option>Pilgrimage</option><option>Corporate / event</option></select></div>
    <div><label for="q-vehicle">Preferred vehicle</label><select id="q-vehicle" name="vehicle"><option>Any suitable vehicle</option>{"".join(f"<option>{f[0]}</option>" for f in FLEET)}</select></div>
   </div>
   <div class="row">
    <div><label for="q-adults">Passengers</label><input id="q-adults" name="adults" type="number" min="1" value="1"></div>
    <div><label for="q-luggage">Luggage (count and size)</label><input id="q-luggage" name="luggage"></div>
   </div>
   <label style="font-weight:400"><input type="checkbox" required style="width:auto;margin-right:6px"> I agree to be contacted about this enquiry and have read the <a href="policies.html#privacy">Privacy Policy</a>.</label>
   <button class="btn" type="submit" style="margin-top:8px">Send enquiry on WhatsApp</button>
  </form>
 </div>
</section>
<section>
 <div class="wrap split">
  <div>
   <h2>Welcome to Har Har Mahadev Tours &amp; Travels</h2>
   <p class="lead">Led by our owner, Honey Rajput, we help you choose a vehicle that suits your route, passenger count, luggage and budget.</p>
   <ul class="check">
    <li>Clear quotations with inclusions and exclusions</li>
    <li>Clean, roadworthy vehicles with the required documents</li>
    <li>Courteous coordination and written trip confirmation</li>
    <li>Passenger safety and compliance with local regulations</li>
   </ul>
   <a class="btn" href="about.html" style="color:var(--navy)">Read about us</a>
  </div>
  <img src="assets/owner_with_car.jpeg" alt="Owner Honey Rajput with a Har Har Mahadev vehicle" style="max-height:460px;width:100%;object-fit:cover">
 </div>
</section>
<section class="alt">
 <div class="wrap">
  <h2>Our Services</h2>
  <div class="grid">{svc_cards}</div>
  <p style="margin-top:20px"><a href="services.html">See all services →</a></p>
 </div>
</section>
<section>
 <div class="wrap">
  <h2>Popular Fleet</h2>
  <p class="lead">Vehicles available for booking. Assigned vehicle and seating are confirmed at booking.</p>
  <div class="grid">{fleet_cards}</div>
  <p style="margin-top:20px"><a href="fleet.html">View the full fleet →</a></p>
 </div>
</section>
<section>
 <div class="wrap">
  <h2>Popular destinations</h2>
  <p class="lead">Himachal Pradesh: Shimla, Manali, Dharamshala, Spiti · Uttarakhand: Haridwar, Rishikesh, Dehradun, Mussoorie, Nainital · Rajasthan: Jaipur, Udaipur, Jodhpur, Pushkar · Punjab and Haryana: Amritsar, Chandigarh, Kurukshetra · Delhi NCR</p>
  <p><a href="tours.html">See tour packages and routes →</a></p>
 </div>
</section>
<section class="alt">
 <div class="wrap split">
  <img src="assets/1.jpeg" alt="Har Har Mahadev cars and tempo traveller on a mountain road" style="width:100%">
  <div>
   <h2>Why Choose Us</h2>
   <ul class="check">
    <li>Customer-first service and honest communication</li>
    <li>Suitable vehicles for families, groups and pilgrims</li>
    <li>Transparent quotes before any advance is paid</li>
    <li>Booking confirmation shared in writing, with driver and vehicle details before pickup</li>
   </ul>
   <a class="btn" href="contact.html" style="color:var(--navy)">Contact us</a>
  </div>
 </div>
</section>
<section class="alt">
 <div class="wrap">
  <h2>Customer Reviews</h2>
  <p class="note">Placeholder text only. Replace with verified customer reviews before going live.</p>
  <div class="grid">
   <div class="card"><h3>Customer Name</h3><span class="tag">Trip type</span><p style="margin-top:8px">Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore.</p></div>
   <div class="card"><h3>Customer Name</h3><span class="tag">Trip type</span><p style="margin-top:8px">Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo.</p></div>
   <div class="card"><h3>Customer Name</h3><span class="tag">Trip type</span><p style="margin-top:8px">Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla.</p></div>
  </div>
 </div>
</section>
<section>
 <div class="wrap" style="text-align:center">
  <h2>Ready to plan your trip?</h2>
  <p class="lead">Send your pickup, destination, date and passenger count. We will reply with a written quote.</p>
  <a class="btn" href="booking.html" style="color:var(--navy)">Request a quote</a>
  <a class="btn wa" href="https://wa.me/{WA_NUMBER}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a>
 </div>
</section>"""
    page("index.html", "Har Har Mahadev Tours & Travels | Car Rental & Outstation Taxi Services",
         "Book cars, SUVs and tempo travellers for local, outstation, airport, pilgrimage and group travel. Contact Har Har Mahadev Tours & Travels for a trip quote.",
         "index.html", home)

    # ---------- ABOUT ----------
    about = f"""
<div class="page-hero"><div class="wrap"><h1>About Us</h1><p>Customer-focused travel and vehicle rental, based in Shimla</p></div></div>
<section><div class="wrap split">
 <img src="assets/owner.jpeg" alt="Honey Rajput, owner of Har Har Mahadev Tours & Travels" style="max-height:520px;width:100%;object-fit:cover">
 <div>
  <h2>Welcome to Har Har Mahadev Tours &amp; Travels</h2>
  <p>We are a customer-focused travel and vehicle rental service led by our owner, Honey Rajput. Whether you need a car for a local journey, an outstation trip, a family holiday, a pilgrimage, an airport transfer or a group tour, we help you choose a vehicle that suits your route, passenger count, luggage and budget.</p>
  <p>Our fleet ranges from economical hatchbacks and comfortable sedans to spacious MPVs, rugged SUVs and tempo travellers. Actual vehicle availability, permit validity and state-specific operating conditions are confirmed at the time of booking.</p>
 </div>
</div></section>
<section class="alt"><div class="wrap">
 <h2>Our Service Values</h2>
 <div class="grid">
  <div class="card"><h3>Customer first</h3><p>Honest communication from the first enquiry to the final drop.</p></div>
  <div class="card"><h3>Clean, roadworthy vehicles</h3><p>Vehicles kept in good condition with appropriate documents.</p></div>
  <div class="card"><h3>Experienced drivers</h3><p>Drivers assigned according to availability and applicable rules.</p></div>
  <div class="card"><h3>Transparent quotations</h3><p>Written quotes showing inclusions, exclusions and payment milestones.</p></div>
  <div class="card"><h3>Safety &amp; compliance</h3><p>Passenger safety and compliance with local regulations on every trip.</p></div>
 </div>
</div></section>
<section><div class="wrap" style="max-width:820px">
 <h2>All-India Travel</h2>
 <p>All-India travel is available on selected routes through vehicles holding the permits, fitness, insurance, tax and other documents required for the relevant vehicle category and journey. Availability depends on the vehicle's registration and permit conditions, destination-state rules, local entry restrictions, road conditions and current operating requirements.</p>
 <p>We will confirm the assigned vehicle and its applicable permissions before the trip. A booking request or quotation does not by itself guarantee that a particular vehicle can operate on every road or in every state.</p>
</div></section>"""
    page("about.html", "About Us | Har Har Mahadev Tours & Travels",
         "Learn about Har Har Mahadev Tours & Travels, led by owner Honey Rajput, offering car and group-vehicle rentals across India from Shimla.",
         "about.html", about)

    # ---------- FLEET ----------
    rows = "".join(
        f"<tr><td><strong>{n}</strong></td><td>{c}</td><td>{s}</td><td>{b}</td></tr>"
        for n, c, s, b, _ in FLEET
    )
    cards = "".join(
        f'<div class="card"><img src="{img}" alt="{name}"><h3>{name}</h3>'
        f'<span class="tag">{cat}</span><p style="margin-top:8px"><strong>Seating:</strong> {seat}</p>'
        f'<p>{best}</p><a class="btn" href="booking.html" style="font-size:14px;padding:8px 14px;color:var(--navy)">Request this vehicle</a></div>'
        for name, cat, seat, best, img in FLEET
    )
    fleet = f"""
<div class="page-hero"><div class="wrap"><h1>Our Fleet</h1><p>From hatchbacks and sedans to MPVs, SUVs and tempo travellers</p></div></div>
<section><div class="wrap"><div class="grid">{cards}</div></div></section>
<section class="alt"><div class="wrap">
 <h2>Quick Comparison</h2>
 <table><thead><tr><th>Vehicle</th><th>Category</th><th>Indicative seating</th><th>Best for</th></tr></thead><tbody>{rows}</tbody></table>
 <p style="margin-top:14px;font-size:14px;color:var(--muted)">Both AC and non-AC vehicles are available. Seating is indicative. Never exceed the approved seating capacity recorded in the vehicle documents. Confirm luggage space, AC, child-seat availability and accessibility needs before booking. Fares are not listed; request a quote for your route.</p>
</div></section>
<section><div class="wrap" style="max-width:820px">
 <h2>Choosing the right vehicle</h2>
 <ul class="check">
  <li>Share your passenger and luggage count so we can recommend a suitable category.</li>
  <li>For pilgrimage or hill routes, tell us the route so we can check road and season conditions.</li>
  <li>Tell us about pets, child seats or accessibility needs at the enquiry stage.</li>
 </ul>
</div></section>"""
    page("fleet.html", "Our Fleet | Har Har Mahadev Tours & Travels",
         "Browse Innova, Innova Crysta, Innova Hycross, Swift Dzire, Wagon R, Ertiga, Thar, Bolero, Jimny, Scorpio, Maruti Van and Tempo Traveller for local, outstation and group travel.",
         "fleet.html", fleet)

    # ---------- SERVICES ----------
    svc_rows = [
        ("Local / within-city rentals", "Point-to-point rides, hourly packages and full-day local use, as quoted."),
        ("Outstation one-way", "One-way intercity travel, subject to route, vehicle and permit availability. Any return or dead-kilometre charge is disclosed in the quote."),
        ("Outstation round trip", "Multi-day or return journeys with agreed kilometres, days, halts and driver arrangements."),
        ("Airport and railway transfers", "Pickup and drop coordinated from the flight or train details you share."),
        ("Tourism and sightseeing", "City tours, hill-station visits, heritage circuits and customised itineraries."),
        ("Pilgrimage tours", "Customised journeys to temples, shrines and pilgrimage destinations, subject to access, road and local restrictions."),
        ("Corporate and event travel", "Employee movement, meetings, conferences, weddings and event transportation."),
        ("Group travel", "Tempo travellers and larger vehicles for families, institutions and groups, subject to applicable approvals."),
        ("Custom packages", "Multi-destination trips with itinerary, vehicle, driver and inclusions confirmed in writing."),
    ]
    srows = "".join(f"<tr><td><strong>{t}</strong></td><td>{d}</td></tr>" for t, d in svc_rows)
    services = f"""
<div class="page-hero"><div class="wrap"><h1>Our Services</h1><p>Local, outstation, airport, pilgrimage, corporate and group travel</p></div></div>
<section><div class="wrap">
 <table><thead><tr><th>Service</th><th>What it includes</th></tr></thead><tbody>{srows}</tbody></table>
</div></section>
<section class="alt"><div class="wrap split">
 <img src="assets/2.jpeg" alt="Swift Dzire on a Himalayan mountain road" style="width:100%">
 <div>
  <h2>Every trip, planned properly</h2>
  <p>Each service is quoted in writing before you pay. Routes, vehicle categories and permit conditions are checked for your specific trip, so you know what is included before you travel.</p>
  <a class="btn" href="booking.html" style="color:var(--navy)">Get a quote</a>
 </div>
</div></section>"""
    page("services.html", "Services | Har Har Mahadev Tours & Travels",
         "Local rentals, outstation one-way and round trips, airport transfers, sightseeing, pilgrimage tours, corporate travel and group travel.",
         "services.html", services)

    # ---------- TOURS ----------
    dests = [
        ("Himachal Pradesh", "Shimla, Manali, Dharamshala, Dalhousie and Spiti (season and route restrictions apply)."),
        ("Uttarakhand", "Haridwar, Rishikesh, Dehradun, Mussoorie, Nainital and pilgrimage circuits (official restrictions apply)."),
        ("Rajasthan", "Jaipur, Udaipur, Jodhpur, Jaisalmer and Pushkar."),
        ("Punjab and Haryana", "Amritsar, Chandigarh, Kurukshetra and other requested routes."),
        ("Delhi NCR and North India", "Circuits built around your dates and group size."),
        ("Pan-India custom tours", "Itinerary and vehicle permissions are checked individually for each trip."),
    ]
    dcards = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in dests)
    tours = f"""
<div class="page-hero"><div class="wrap"><h1>Tour Packages &amp; Destinations</h1><p>Routes we can arrange. Every itinerary is quoted for your dates.</p></div></div>
<section><div class="wrap"><div class="grid">{dcards}</div></div></section>
<section class="alt"><div class="wrap" style="max-width:820px">
 <h2>What each tour quote covers</h2>
 <ul class="check">
  <li>Route overview, suggested duration and day-wise itinerary</li>
  <li>Vehicle options and driver arrangements</li>
  <li>Inclusions and exclusions (tolls, parking, state taxes, driver allowance, night charges, GST where applicable)</li>
  <li>Seasonal and road-condition notes</li>
 </ul>
 <p style="margin-top:16px"><a class="btn" href="booking.html" style="color:var(--navy)">Request a custom tour quote</a></p>
 <p class="note">Access to restricted, permit-controlled, seasonal or closed roads is not guaranteed. We confirm feasibility before you book.</p>
</div></section>"""
    page("tours.html", "Tour Packages & Destinations | Har Har Mahadev Tours & Travels",
         "Customised tour packages across Himachal Pradesh, Uttarakhand, Rajasthan, Punjab, Haryana and North India.",
         "tours.html", tours)

    # ---------- BOOKING ----------
    steps = [
        "Send your pickup, destination, date, time, passenger count, luggage and preferred vehicle.",
        "We check vehicle availability, route suitability and applicable permit conditions.",
        "You receive a written quote showing inclusions, exclusions, extra charges and payment milestones.",
        "Confirm by accepting the quote and paying the agreed advance through an authorised payment method.",
        "We share the booking confirmation and, when assigned, the vehicle and driver details before pickup.",
        "At trip completion, settle any disclosed balance or approved extra charges and share your feedback.",
    ]
    step_html = "".join(f"<li>{s}</li>" for s in steps)
    booking = f"""
<div class="page-hero"><div class="wrap"><h1>How Booking Works</h1><p>A booking request is an enquiry until you receive our written confirmation</p></div></div>
<section><div class="wrap split">
 <div><h2>Six simple steps</h2><ol class="steps">{step_html}</ol>
  <p class="note">Your trip is confirmed only after you receive a written booking confirmation from us.</p>
 </div>
 {booking_form(vehicle_names)}
</div></section>"""
    page("booking.html", "How Booking Works | Har Har Mahadev Tours & Travels",
         "Request a cab or tour quote. Send your trip details and receive a written quotation with inclusions, exclusions and payment milestones.",
         "booking.html", booking)

    # ---------- FAQ ----------
    faqs = [
        ("Do you provide cars for outstation trips?", "Yes. Local, one-way, round-trip and multi-day journeys can be requested. Availability and route suitability are confirmed before booking."),
        ("Are your vehicles available for all-India travel?", "Selected vehicles can be arranged for inter-state travel where the vehicle holds the required valid permits and documents. Permit coverage and destination restrictions are checked for the specific trip."),
        ("Which vehicles can I book?", "Innova, Innova Crysta, Innova Hycross, Swift Dzire, Wagon R, Ertiga, Thar, Bolero, Jimny, Scorpio, Maruti Van and Tempo Traveller. Actual availability on your dates is confirmed at booking."),
        ("How many passengers can travel?", "It depends on the registered seating capacity of the assigned vehicle. Share your passenger and luggage counts so we can recommend a suitable vehicle."),
        ("How do I get a fare?", "Send the route, date, time, passenger count, trip type and preferred vehicle. We will provide a written quotation with inclusions and exclusions."),
        ("Does the fare include tolls, parking and state taxes?", "The quotation specifies each inclusion. Check it before confirming; excluded charges may be payable separately as disclosed."),
        ("Is an advance required?", "An advance may be required to confirm a booking. The amount and due date are shared in the written quotation."),
        ("Can I change my pickup time or itinerary?", "Contact us as early as possible. Changes depend on driver, vehicle, route and permit availability and may change the fare."),
        ("Can I book an airport pickup?", "Yes. Share your flight details, terminal, pickup time, passenger count and luggage. Any flight-delay waiting arrangement is stated in the quote."),
        ("Are vehicles air-conditioned?", "Both AC and non-AC vehicles are available. Tell us which you need when you enquire."),
        ("Can I request a female driver or child seat?", "You may request these at the enquiry stage. Arrangements are subject to availability and are confirmed in writing."),
        ("Are pets allowed?", "Pet travel must be requested in advance and is subject to vehicle and operator approval."),
        ("What if the vehicle breaks down?", "Contact the support number in your confirmation. We will make reasonable efforts to arrange assistance or an alternative, subject to local availability and conditions."),
        ("How do I cancel and get a refund?", "Contact us with your booking ID. Charges and refund eligibility follow the cancellation policy disclosed and accepted at booking. See the Cancellation &amp; Refund section of our Policies."),
        ("Do you provide a bill or invoice?", "A booking receipt or invoice is provided as applicable. GST details and tax treatment are shown where the business is registered and the transaction is taxable."),
        ("Can I carry extra luggage?", "Tell us the number and approximate size of bags. We will suggest a suitable vehicle; unsafe overloading is not allowed."),
        ("Do you offer customised tour packages?", "Yes. Share your destinations, dates, traveller count, hotel requirements and budget range for a customised proposal."),
        ("Are driver meals and accommodation included?", "The quotation states whether driver allowance, meals, accommodation and night charges are included or payable separately."),
    ]
    fhtml = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    faq = f"""
<div class="page-hero"><div class="wrap"><h1>Frequently Asked Questions</h1><p>Quick answers before you book</p></div></div>
<section><div class="wrap" style="max-width:860px">{fhtml}
 <p style="margin-top:20px">Still have a question? <a href="contact.html">Contact us</a> or <a href="https://wa.me/{WA_NUMBER}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a>.</p>
</div></section>"""
    page("faq.html", "FAQs | Har Har Mahadev Tours & Travels",
         "Answers to common questions about outstation cabs, fares, advances, vehicles, luggage, cancellations and tours.",
         "faq.html", faq)

    # ---------- CONTACT ----------
    contact = f"""
<div class="page-hero"><div class="wrap"><h1>Contact Us</h1><p>Call, WhatsApp or email us to plan your trip</p></div></div>
<section><div class="wrap split">
 <div>
  <h2>Har Har Mahadev Tours &amp; Travels</h2>
  <p><strong>Owner:</strong> Honey Rajput</p>
  <p><strong>Office address:</strong><br>{ADDRESS}</p>
  <p><strong>Phone / WhatsApp:</strong> <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
  <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <p><a class="btn" href="{MAPS_URL}" target="_blank" rel="noopener" style="color:var(--navy)">Open in Google Maps</a>
     <a class="btn wa" href="https://wa.me/{WA_NUMBER}" target="_blank" rel="noopener">WhatsApp us</a></p>
  <div class="note" style="margin-top:18px"><strong>Enquiry acknowledgement:</strong> Thank you for contacting Har Har Mahadev Tours &amp; Travels. We have received your enquiry. Our team will check the route, vehicle availability and fare details and contact you shortly. Your trip is confirmed only after you receive a booking confirmation from us.</div>
 </div>
 <div>
  <h2>Send us a message</h2>
  <p>Prefer a quick reply? Use the quote form on our <a href="booking.html">booking page</a>; it opens WhatsApp with your details filled in.</p>
  <p><strong>Open 24/7</strong><br>Instagram: <a href="{IG_URL}">harharmahadevtravels05</a> · Facebook: <a href="{FB_URL}">Har Har Mahadev Travels</a></p>
  <img src="assets/owner.jpeg" alt="Honey Rajput" style="max-height:340px;width:100%;object-fit:cover;object-position:50% 22%;border-radius:14px">
 </div>
</div></section>"""
    page("contact.html", "Contact Us | Har Har Mahadev Tours & Travels",
         "Contact Har Har Mahadev Tours & Travels in Shimla. Call or WhatsApp +91 82787 78923 or email for a trip quote.",
         "contact.html", contact)

    # ---------- POLICIES ----------
    policies = f"""
<div class="page-hero"><div class="wrap"><h1>Policies</h1><p>Terms &amp; Conditions · Cancellation &amp; Refund · Privacy Policy</p></div></div>
<section><div class="wrap policy" style="max-width:860px">
 <p class="note"><strong>Draft policies.</strong> Please have these reviewed against the business structure, vehicle documents and applicable Indian laws before relying on them.</p>

 <h2 id="terms">Terms &amp; Conditions</h2>
 <h3>Booking and confirmation</h3><p>A booking request is an enquiry until the company issues written confirmation and receives any required advance. Confirmation states trip dates, pickup and drop, vehicle category, fare, inclusions, exclusions and payment schedule.</p>
 <h3>Customer information</h3><p>Customers must provide accurate contact, passenger, luggage, pickup, destination and itinerary details. Material changes may affect price, vehicle suitability or availability.</p>
 <h3>Vehicle and substitution</h3><p>The company makes reasonable efforts to provide the confirmed category. If a vehicle is unavailable due to breakdown or circumstances beyond reasonable control, an equivalent or upgraded alternative may be offered with customer approval. Any price difference is agreed before dispatch.</p>
 <h3>Permits and route restrictions</h3><p>Trips are subject to valid vehicle documents, permits, state taxes, local permissions, road conditions, restricted-area rules and lawful driver working limits. The company may decline or modify a route that cannot lawfully or safely be served.</p>
 <h3>Fare and inclusions</h3><p>The written quotation governs the booking. It states whether the fare includes driver allowance, fuel, tolls, parking, state and interstate taxes, entry fees, waiting, night charges and GST, where applicable. Excluded items are stated.</p>
 <h3>Extra kilometres, hours and days</h3><p>Additional distance, waiting, extra stops, itinerary changes, late-night use or extensions may attract additional charges only as disclosed in the quotation or agreed before the extra service.</p>
 <h3>Passenger conduct and safety</h3><p>Passengers follow seat-belt and safety instructions, do not exceed the approved seating capacity, and do not ask the driver to break traffic laws. Smoking, alcohol, illegal substances, dangerous goods and vehicle damage are prohibited.</p>
 <h3>Driver and working hours</h3><p>Drivers are assigned according to availability and applicable rules. Mandatory rest, route conditions and lawful driving-hour limits may require breaks, driver changes or schedule adjustments.</p>
 <h3>Pickup delays and no-show</h3><p>The confirmation specifies any grace period and waiting charge. If the passenger cannot be contacted or is absent after the agreed period, the trip may be treated as a no-show and disclosed cancellation charges may apply.</p>
 <h3>Luggage and belongings</h3><p>Customers ensure luggage fits safely. The company is not responsible for items left behind unless recovered; reasonable assistance is provided to return recovered belongings. Keep valuables and essential documents with you.</p>
 <h3>Pets, child seats and accessibility</h3><p>These needs must be disclosed at booking and are subject to vehicle availability and safety requirements. They are not assumed to be provided unless confirmed in writing.</p>
 <h3>Breakdown, accident and force majeure</h3><p>For breakdown, accident, severe weather, road closure, civil disruption, government restriction or other events beyond reasonable control, the company makes reasonable efforts to assist, arrange an alternative or revise the itinerary. Refunds and additional costs are handled under the booking terms and applicable law.</p>
 <h3>Complaints and disputes</h3><p>Contact us promptly at {PHONE_DISPLAY} or {EMAIL} with your booking reference and supporting details. The company will attempt a fair resolution. Applicable law and the competent courts or consumer forums will apply, subject to mandatory consumer rights and jurisdiction rules.</p>
 <h3>Changes to terms</h3><p>The current version and effective date are shown on this page. Changes do not retrospectively remove rights already attached to a confirmed booking.</p>

 <h2 id="cancellation" style="margin-top:44px">Cancellation &amp; Refund Policy</h2>
 <p>Cancellation windows below are proposed and may be revised to match actual operating costs. The applicable schedule is shown in every quotation and booking confirmation.</p>
 <table><thead><tr><th>When the customer cancels</th><th>Refund treatment</th></tr></thead><tbody>
  <tr><td>More than 72 hours before pickup</td><td>Advance refunded, less any clearly disclosed, reasonable, non-recoverable booking or payment costs.</td></tr>
  <tr><td>24–72 hours before pickup</td><td>A disclosed cancellation charge may apply; the remaining eligible amount is refunded.</td></tr>
  <tr><td>Less than 24 hours before pickup, or after dispatch</td><td>A higher disclosed charge may apply, within the booking terms and applicable law.</td></tr>
  <tr><td>No-show or customer unreachable</td><td>May be treated as a late cancellation after the confirmed waiting period, if disclosed in advance.</td></tr>
  <tr><td>Trip shortened after start</td><td>Charges for services already provided and committed costs may be deducted; any eligible balance is assessed.</td></tr>
 </tbody></table>
 <h3 style="margin-top:20px">Cancellation by the company</h3><p>If the company cancels a confirmed trip and cannot offer an alternative the customer accepts, the customer receives a refund of the amount paid for the service not provided. If the customer accepts an alternative, any fare difference is agreed in advance.</p>
 <h3>How to request a refund</h3>
 <ul class="check">
  <li>Submit the cancellation by phone or WhatsApp on {PHONE_DISPLAY}, or by email to {EMAIL}, quoting your booking ID.</li>
  <li>We acknowledge the request and share the applicable calculation.</li>
  <li>Approved refunds are normally initiated within 5–10 business days. Credit time depends on your bank, card issuer or payment provider.</li>
  <li>Refunds are made to the original payment method unless another lawful method is agreed.</li>
 </ul>

 <h2 id="privacy" style="margin-top:44px">Privacy Policy</h2>
 <h3>Information we collect</h3><p>Name, phone number, email, trip details, pickup and drop locations, payment references and customer communications.</p>
 <h3>Why we use it</h3><p>To respond to enquiries, fulfil bookings, provide customer support, reconcile payments, meet safety and legal requirements.</p>
 <h3>Who we share it with</h3><p>Assigned drivers, vehicle operators, payment processors, website and hosting providers, and authorities where legally required. We share only what is necessary.</p>
 <h3>Retention and security</h3><p>We keep information only as long as needed for bookings, accounts and legal obligations, and apply reasonable access controls and safeguards.</p>
 <h3>Marketing</h3><p>Promotional messages are sent only with appropriate consent, and you can opt out at any time.</p>
 <h3>Your requests</h3><p>To access, correct or delete your information, or to raise a grievance, contact {EMAIL} or {PHONE_DISPLAY}.</p>
 <p>We never ask for card PINs, OTPs or unnecessary identity documents through this website. Online payments go through a reputable payment gateway, which has its own terms and privacy notice.</p>
 <p style="font-size:14px;color:var(--muted)">Last Updated Terms &amp; Conditions: Effective Date – 08 December 2026<br>Last Updated Cancellation &amp; Refund Policy: Effective Date – 08 December 2026<br>Last updated Privacy Policy: Effective Date – 08 December 2026</p>
</div></section>"""
    page("policies.html", "Policies | Har Har Mahadev Tours & Travels",
         "Terms & Conditions, Cancellation & Refund Policy and Privacy Policy for Har Har Mahadev Tours & Travels.",
         "policies.html", policies)


if __name__ == "__main__":
    build()
    print("built:", sorted(f for f in os.listdir(OUT) if f.endswith(".html")))

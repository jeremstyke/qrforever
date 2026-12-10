# English usage pages (/en/...). "fr" = matching French slug (hreflang).
# Fields: slug, fr, type, cap, nav, title, desc, h1, lead, body (HTML), faq [(q, a)]

PAGES_EN = [
dict(slug="wifi-qr-code", fr="qr-code-wifi", type="wifi", cap="Free Wi-Fi", nav="Wi-Fi QR code",
title="Free Wi-Fi QR code generator: share Wi-Fi without the password",
desc="Create a free Wi-Fi QR code: guests scan it and join your network without typing the password. No sign-up, works forever, iPhone and Android.",
h1="Wi-Fi QR code: guests join your network in one scan",
lead="Enter your network name and password. Guests, customers or renters point their camera at the code and connect, without typing anything.",
body="""<h2>How a Wi-Fi QR code works</h2>
<p>The QR code holds your network name (SSID), the security type and the password in a format phones understand. On a recent iPhone or Android phone, people open the camera, point it at the code and tap "Join network". Nobody has to read or type the password.</p>
<p>The code is generated in your browser: your Wi-Fi password is never sent anywhere, not to us and not to any other site.</p>
<h2>Where to use it</h2>
<ul><li><b>At home</b>: on the fridge or by the door, for friends and family.</li>
<li><b>Airbnb, vacation rental, B&amp;B</b>: in the welcome book, to stop the "what's the Wi-Fi password?" messages.</li>
<li><b>Café, restaurant, waiting room</b>: on tables or at the counter, with a "Free Wi-Fi" caption.</li>
<li><b>Office or meeting room</b>: for the guest network.</li></ul>
<h2>Good to know</h2>
<p>If you change your router password, make a new QR code: the old one still contains the old password. Choose "WPA / WPA2 / WPA3" for almost every modern router, "None" for an open network, and tick "Hidden network" if your network is hidden.</p>
<p>For a public place, use a guest network separate from your main one: it is safer, and most routers let you create one.</p>
""",
faq=[("Does a Wi-Fi QR code work on iPhone?","Yes. The iPhone camera recognizes Wi-Fi QR codes and offers to join the network. On Android, the camera or Google Lens does the same."),
("Is my password sent anywhere?","No. The code is calculated in your browser and nothing is sent to a server."),
("Does a Wi-Fi QR code expire?","No. It works as long as your network name and password stay the same.")]),

dict(slug="restaurant-menu-qr-code", fr="qr-code-menu-restaurant", type="url", cap="Our menu", nav="Restaurant menu QR code",
title="Free restaurant menu QR code for your tables",
desc="Make a free QR code for your restaurant menu: customers scan it at the table and see your menu on their phone. No subscription, it never stops working.",
h1="Restaurant menu QR code, free and for good",
lead="Put your menu online, paste the link, and print a code for your tables. Customers scan it and read your menu on their phone.",
body="""<h2>In 3 steps</h2>
<ol><li><b>Put your menu online</b>: a page on your website, a PDF on Google Drive or Dropbox, or a page from your booking tool.</li>
<li><b>Paste the link here</b>, add your colors and logo, and a caption such as "Our menu".</li>
<li><b>Download and print</b> the SVG for table cards, stickers or the window.</li></ol>
<h2>Tip: a link that never changes</h2>
<p>Point the QR code to a page you can update, such as yoursite.com/menu. When the menu changes, update the page, not the code. If you need to switch the link itself, use our <a href="/en/dynamic-qr-code/">free dynamic QR code</a>.</p>
<h2>Printing tips</h2>
<p>At least 3 cm (1.2 in) wide on a table card, dark dots on a light background, and a short caption so people know what they will see. Test the code with two different phones before printing a whole batch.</p>""",
faq=[("Is the menu QR code really free?","Yes. No trial, no subscription, and the code never stops working."),
("Can I use a PDF menu?","Yes. Upload the PDF to Google Drive, Dropbox or your website, make the link public, and paste it here."),
("What if my menu changes?","Update the page or PDF behind the link. If the link itself must change, create a free dynamic QR code.")]),

dict(slug="google-review-qr-code", fr="qr-code-avis-google", type="url", cap="Leave us a review", nav="Google review QR code",
title="Free Google review QR code: get more customer reviews",
desc="Create a free QR code that opens your Google review form. Customers scan, tap the stars and write a review in seconds. No sign-up needed.",
h1="Google review QR code: more reviews in one scan",
lead="Send happy customers straight to your Google review form. One scan, a few taps, and the review is posted.",
body="""<h2>Find your review link</h2>
<p>Open your Google Business Profile (search your business name on Google while signed in, or use the Google Business Profile app), then choose "Ask for reviews" or "Get more reviews". Google gives you a short link that opens the review form directly. Paste it in the field above.</p>
<h2>Where to place the code</h2>
<ul><li>On the counter or next to the card reader.</li>
<li>On receipts, invoices and delivery bags.</li>
<li>On a small card handed over with the order.</li></ul>
<p>Add a caption such as "Leave us a review" and keep the code at least 2 cm (0.8 in) wide.</p>
<h2>What works (and what to avoid)</h2>
<p>Ask at the right moment, when the customer is happy. Google does not allow offering a reward in exchange for reviews, or asking only happy customers: keep the request open to everyone.</p>""",
faq=[("Where do I find my Google review link?","In your Google Business Profile, under \"Ask for reviews\" or \"Get more reviews\"."),
("Does the code open the review form directly?","Yes, if you use the review link given by Google."),
("Can I offer a discount for a review?","No. Google's rules forbid rewarding reviews.")]),

dict(slug="business-card-qr-code", fr="qr-code-carte-de-visite", type="vcard", cap="Save my contact", nav="Business card QR code",
title="Free business card QR code (vCard)",
desc="Make a free vCard QR code for your business card: people scan it and save your name, phone, email and website to their contacts in one tap.",
h1="Business card QR code: save your contact in one scan",
lead="Fill in your details, and anyone who scans the code can add you to their contacts in one tap, with no typing mistakes.",
body="""<h2>How it works</h2>
<p>The QR code contains a vCard, the standard contact format. iPhone and Android open it as a new contact, pre-filled with your name, company, phone, email and website. The person only taps "Save".</p>
<h2>Where to put it</h2>
<ul><li>On the back of your business card.</li>
<li>On your trade show badge or stand.</li>
<li>In your email signature or on a slide at the end of a talk.</li></ul>
<h2>Tips</h2>
<p>Only fill in what you want to share: the more fields, the denser the code. Print it at least 2 cm (0.8 in) wide and test it before ordering your cards.</p>""",
faq=[("What is a vCard QR code?","A QR code that contains your contact details in the vCard format, so phones can save them directly."),
("Does it work on iPhone and Android?","Yes, both open it as a new contact."),
("Are my details stored by you?","No. The code is created in your browser and nothing is sent to us.")]),

dict(slug="free-qr-code-no-sign-up", fr="qr-code-gratuit-sans-inscription", type="url", cap="", nav="QR code no sign-up",
title="Free QR code generator: no sign-up, no expiry",
desc="Create a QR code free with no sign-up, no email and no trial. Your code is static, so it never expires. Colors, logo and HD downloads included.",
h1="Free QR code, no sign-up and no time limit",
lead="No account, no email, no credit card. Make your QR code, download it, and it works for good.",
body="""<h2>Why so many "free" QR codes stop working</h2>
<p>Many generators create a dynamic QR code that goes through their server. After a free trial, often 14 days, they switch it off until you pay. Codes already printed on menus, flyers or packaging then lead to an error page.</p>
<h2>What is free here</h2>
<ul><li>Static QR codes that never expire, with no account.</li>
<li>Colors, gradients, dot shapes, your logo and a caption.</li>
<li>HD PNG and SVG downloads for print.</li>
<li>Link, text, Wi-Fi, contact card, email, SMS and phone codes.</li></ul>
<h2>The only trade-off</h2>
<p>A static code cannot be edited after printing, because the link is written inside it. If you need that, our <a href="/en/dynamic-qr-code/">dynamic QR code</a> is free too, with a free account.</p>""",
faq=[("Do I need an account?","No, not for static QR codes."),
("Is there a limit on how many codes I can make?","No. Make as many as you want."),
("Will my QR code expire?","No. A static QR code works as long as the link inside it works.")]),

dict(slug="qr-code-with-logo", fr="qr-code-avec-logo", type="url", cap="", nav="QR code with logo",
title="Free QR code with logo: add your logo in the center",
desc="Add your logo to a QR code for free. Upload your image, pick your colors, and download an HD QR code that stays readable. No sign-up.",
h1="QR code with logo, free",
lead="Upload your logo, choose your colors, and download a branded QR code that still scans everywhere.",
body="""<h2>Why the code stays readable with a logo</h2>
<p>QR codes contain error correction: part of the code can be hidden and phones still read it. When you add a logo, we automatically switch to the highest correction level, so the logo can cover the center without breaking the code.</p>
<h2>The right settings</h2>
<ul><li>Use a square logo with a transparent or white background.</li>
<li>Keep dark dots on a light background.</li>
<li>Do not make the logo too big: the center is enough.</li>
<li>Always test with two different phones before printing.</li></ul>
<h2>Going further</h2>
<p>Match the dots and corners to your brand colors, add a caption such as "Scan me", and download the SVG for print at any size.</p>""",
faq=[("Is adding a logo free?","Yes, with no account and no watermark."),
("Which file formats are accepted?","PNG, JPG, SVG and WebP."),
("Is my logo uploaded to your server?","No. It stays in your browser.")]),

dict(slug="ai-qr-code", fr="qr-code-sur-photo", type="url", cap="", nav="AI QR code",
title="Free AI QR code generator: describe your business, AI designs it",
desc="Create a free QR code with AI: describe your business, it draws the logo and picks the colors, shapes and caption. No sign-up.",
h1="Free AI QR code: AI designs it for you",
lead="Tap \"Create my QR code with AI\" and describe your business or the style you want: Neapolitan pizzeria, chic hair salon black and gold, rustic wedding. The AI draws an original logo for the center and picks matching colors, dot shapes and a caption.",
body="""<h2>How it works</h2>
<p>Write a short description, for example "a slice of pizza" or "initials JD in gold". The AI draws a small SVG icon designed to stay clear in the center of a QR code, even printed small. It also picks everything else in the same theme: the dot color (sometimes a gradient), the corner color, a lightly tinted background, the dot shape and a caption such as \"Scan for our menu\": tomato red and brown for a pizzeria, coffee tones for a tea room, green for a florist. The colors stay dark on a light background so every phone can read the code.</p>
<h2>Free, with a daily limit</h2>
<p>You get one free AI logo per day. If you do not like the result, a short 10-second ad lets you create another one, up to 3 more that day. That is what pays for the service. The QR code itself stays free, with no sign-up and no end date.</p>
<h2>Describe your logo well</h2>
<ul><li><b>One object</b>: "a steaming coffee cup" works better than "a coffee with croissants, a shop window and a cat".</li>
<li><b>Your trade or product</b>: bakery, plumber, hair salon, food truck, mountain cabin.</li>
<li><b>A color if it matters</b>: "golden scissors", "an apple green leaf".</li>
<li><b>Initials</b>: up to 3 letters, for example "initials MB, elegant style".</li></ul>
<p>Not convinced? Change a word and try again. You can also adjust the colors by hand afterwards.</p>
<h2>An original logo, never a brand</h2>
<p>The AI always draws a new icon. It does not copy the logo of a brand, a chain or a famous character, even if asked: it suggests a generic icon for the same activity instead. If you already have your own logo, simply upload it in "Logo in the center".</p>
<h2>Before printing</h2>
<p>Test the code with two or three phones. Download it as SVG for print: the logo and the code stay sharp at any size. If you may change the link later without reprinting, create a free dynamic QR code instead: the logo and colors are saved with it.</p>""",
faq=[("Is the AI logo free?","Yes, one per day for free. After that, a short 10-second ad lets you create up to 3 more."),
("Can I use the logo elsewhere?","The logo is designed for the center of the QR code. It is original, but for a real company logo, a designer is a better choice."),
("Can the AI recreate my franchise logo?","No, it does not copy any brand. If you have the right to use that logo, upload the file in \"Logo in the center\"."),
("Will the code still scan?","Yes: we switch to the highest error correction and the chosen colors stay dark on a light background. Still, test before printing.")]),

dict(slug="instagram-qr-code", fr="qr-code-instagram", type="url", cap="Follow us on Instagram", nav="Instagram QR code",
title="Free Instagram QR code for your profile",
desc="Create a free Instagram QR code that opens your profile. Add your colors and a caption, download it in HD, and print it anywhere. No sign-up.",
h1="Instagram QR code: get followers in one scan",
lead="Paste your Instagram profile link and print a code that opens your profile in the app.",
body="""<h2>Find your profile link</h2>
<p>Your link is instagram.com/ followed by your username, for example instagram.com/yourshop. Paste it above: we detect Instagram and can apply matching colors and a "Follow us on Instagram" caption.</p>
<h2>Where to show it</h2>
<ul><li>In your shop, on the counter or the window.</li>
<li>On packaging, flyers and business cards.</li>
<li>At events and markets.</li></ul>
<h2>Tips</h2>
<p>Instagram also has its own QR code in the app, but you cannot customize it much. Here you choose the colors, add your logo and download an SVG for print.</p>""",
faq=[("Does it open the Instagram app?","Yes, on phones with Instagram installed, the profile opens in the app."),
("Can I use the Instagram logo?","Use only the official logo files provided by Instagram, following their brand rules."),
("Does the code expire?","No, it works as long as your profile exists.")]),

dict(slug="facebook-qr-code", fr="qr-code-facebook", type="url", cap="Follow us on Facebook", nav="Facebook QR code",
title="Free Facebook QR code for your page or group",
desc="Make a free QR code for your Facebook page, group or event. Customize colors and caption, download in HD. No sign-up, never expires.",
h1="Facebook QR code: your page in one scan",
lead="Paste the link to your Facebook page, group or event and print a code people can scan anywhere.",
body="""<h2>Which link to use</h2>
<p>Open your page or group on Facebook, copy the address from your browser (facebook.com/yourpage) or use "Share" then "Copy link". Paste it above.</p>
<h2>Ideas</h2>
<ul><li>A sign in your shop: "Follow us for news and offers".</li>
<li>Flyers for an event, pointing to the Facebook event.</li>
<li>A community notice board, pointing to your group.</li></ul>
<h2>Tips</h2>
<p>Keep the caption short, test the code before printing, and use the SVG file for large formats.</p>""",
faq=[("Does it work for Facebook groups and events?","Yes, any public Facebook link works."),
("Does it open the Facebook app?","On phones with the app installed, usually yes."),
("Is it free?","Yes, with no account and no expiry.")]),

dict(slug="whatsapp-qr-code", fr="qr-code-whatsapp", type="url", cap="Chat with us on WhatsApp", nav="WhatsApp QR code",
title="Free WhatsApp QR code: start a chat in one scan",
desc="Create a free WhatsApp QR code that opens a chat with your number, with an optional ready-made message. No sign-up, never expires.",
h1="WhatsApp QR code: a chat in one scan",
lead="Customers scan the code and a WhatsApp chat with you opens, ready to send.",
body="""<h2>Build the right link</h2>
<p>Use wa.me/ followed by your full number in international format, with no +, spaces or leading zero: for a US number, wa.me/15551234567. To pre-fill a message, add ?text= and your message, for example wa.me/15551234567?text=Hello.</p>
<h2>Who it is for</h2>
<ul><li>Shops and restaurants taking orders or bookings.</li>
<li>Tradespeople and freelancers who want quick quote requests.</li>
<li>Rentals and hosts, for guest questions.</li></ul>
<h2>Good to know</h2>
<p>The person needs WhatsApp installed. Your number is visible to anyone who scans the code, so use a business number if you prefer.</p>""",
faq=[("What link format does WhatsApp use?","wa.me/ followed by the full international number, without + or spaces."),
("Can I add a pre-filled message?","Yes, add ?text= and your message to the link."),
("Is my number shared?","Yes, with whoever scans the code, as with any WhatsApp contact link.")]),

dict(slug="youtube-qr-code", fr="qr-code-youtube", type="url", cap="Subscribe", nav="YouTube QR code",
title="Free YouTube QR code for a video or channel",
desc="Create a free YouTube QR code for a video, playlist or channel. Custom colors, caption and HD download. No sign-up, never expires.",
h1="YouTube QR code: your video or channel in one scan",
lead="Paste a video, playlist or channel link and print a code that opens it in the YouTube app.",
body="""<h2>Which link to choose</h2>
<p>For a video, use "Share" then "Copy link" (youtu.be/...). For your channel, use youtube.com/@yourname. For a playlist, copy its link from the playlist page.</p>
<h2>Ideas</h2>
<ul><li>A tutorial video on product packaging or a user manual.</li>
<li>Your channel on business cards and flyers.</li>
<li>A video message on a greeting card or invitation.</li></ul>
<h2>Tip</h2>
<p>To send people to a specific moment, add ?t= and the number of seconds to the video link.</p>""",
faq=[("Can the code open a precise moment of the video?","Yes, add ?t= followed by the seconds to the link."),
("Does it open the YouTube app?","On phones with the app, yes."),
("Is it free forever?","Yes, it is a static code with no expiry.")]),

dict(slug="pdf-qr-code", fr="qr-code-pdf", type="url", cap="Download the document", nav="PDF QR code",
title="Free PDF QR code: open a document in one scan",
desc="Create a free QR code for a PDF: put your file online, paste the link and print. Menus, brochures, manuals. No sign-up, never expires.",
h1="PDF QR code: open a document in one scan",
lead="Put your PDF online, paste the link, and anyone who scans the code opens the document on their phone.",
body="""<h2>Put your PDF online</h2>
<p>Upload the file to Google Drive, Dropbox, OneDrive or your website, then share it with "Anyone with the link". Copy that link and paste it above. Test it in a private browser window to check that it opens without signing in.</p>
<h2>Keep the same QR code when the PDF changes</h2>
<p>On Google Drive, "Manage versions" lets you replace the file while keeping the same link. On your website, overwrite the file with the same name. Or use a <a href="/en/dynamic-qr-code/">free dynamic QR code</a> and change the link whenever you want.</p>
<h2>Is your PDF too heavy?</h2>
<p>A big PDF loads slowly on mobile data. Compress it before putting it online so it opens quickly.</p>""",
faq=[("Can a QR code contain the PDF itself?","No, a QR code is too small. It contains a link to the PDF stored online."),
("Which hosting should I use?","Google Drive, Dropbox, OneDrive or your website, with public sharing turned on."),
("Can I update the PDF later?","Yes, by replacing the file at the same link, or with a dynamic QR code.")]),

dict(slug="wedding-qr-code", fr="qr-code-mariage", type="url", cap="Share your photos", nav="Wedding QR code",
title="Free wedding QR code: photos, registry, schedule",
desc="Free wedding QR codes in your colors: photo sharing album, gift registry, schedule, Wi-Fi. No sign-up, they never expire.",
h1="Wedding QR codes in your colors",
lead="One code for the shared photo album, one for the registry, one for the Wi-Fi. All free, all matching your decor.",
body="""<h2>Ideas that really help</h2>
<ul><li><b>Shared photo album</b>: a Google Photos or iCloud shared album link, so guests add their pictures.</li>
<li><b>Registry</b>: on the invitation, pointing to your registry page.</li>
<li><b>Schedule and directions</b>: your wedding website or a Google Maps link to the venue.</li>
<li><b>Wi-Fi</b>: a Wi-Fi code at the venue.</li></ul>
<h2>Codes that match your decor</h2>
<p>Pick your wedding colors for the dots and corners, add your initials as a logo, and a caption such as "Share your photos". Download the SVG for your stationery.</p>
<h2>Before printing</h2>
<p>Test each code with two phones, check that shared albums are open to guests, and print at least 2.5 cm (1 in) wide on table cards.</p>""",
faq=[("Which album works best for guests?","A shared Google Photos or iCloud album with contributions turned on."),
("Can the codes match our colors?","Yes, choose any colors, add a logo or initials and a caption."),
("Will the codes still work after the wedding?","Yes, they never expire.")]),

dict(slug="google-maps-qr-code", fr="qr-code-google-maps", type="url", cap="Find us", nav="Google Maps QR code",
title="Free Google Maps QR code to an address",
desc="Create a free Google Maps QR code: people scan it and get directions to your shop, venue or rental. No sign-up, never expires.",
h1="Google Maps QR code: directions in one scan",
lead="Paste your Google Maps link and people get directions to your door on their phone.",
body="""<h2>Get the link</h2>
<p>Search your address or business on Google Maps, tap "Share" and copy the link (maps.app.goo.gl/...). Paste it above.</p>
<h2>Uses</h2>
<ul><li>Invitations and event flyers.</li>
<li>Rental welcome books: parking, the nearest bakery, the beach.</li>
<li>Business cards and delivery instructions.</li></ul>
<h2>Good to know</h2>
<p>The link opens Google Maps on Android and in the browser or Google Maps app on iPhone. Check the pin is in the right place before printing.</p>""",
faq=[("Does it open the Maps app?","On Android, yes. On iPhone, it opens Google Maps if installed, otherwise the browser."),
("Can I point to a business listing?","Yes, share the business listing from Google Maps."),
("Is it free?","Yes, with no expiry.")]),

dict(slug="qr-code-scam", outil="verif", fr="qr-code-arnaque", type="url", cap="", nav="QR code scams",
title="QR code scams (quishing): how to spot a fake QR code",
desc="Fake QR codes on parking meters or in emails: how QR code scams (quishing) work, the warning signs, and what to do if you scanned one.",
h1="QR code scams: spot a fake QR code before you scan",
lead="A QR code is just a hidden link. Scammers use that to send you to fake sites. Here is how to spot them, and what to do if it is too late.",
body="""<h2>How the scam works</h2>
<p>"Quishing" (QR code phishing): a scammer sticks a fake QR code over the real one on a parking meter or EV charger, slips it into a fake parking ticket, or emails it ("parcel on hold", "confirm your account"). The code leads to a fake site that asks for your card or passwords.</p>
<h2>Warning signs</h2>
<ul><li><b>A sticker</b> placed over another code, misaligned or peeling.</li>
<li><b>A strange address</b>: before opening, read the link your phone shows. A changed letter or an unusual ending should stop you. The padlock proves nothing.</li>
<li><b>Urgency</b>: "pay within 24 hours", "final notice".</li></ul>
<p>The right reflex: a QR code is almost never mandatory. Pay through the official app, and type official addresses yourself.</p>
<h2>If you gave your details</h2>
<p>Call your bank to block your card, change your passwords, and report the fraud to the police or your national fraud reporting service, keeping a photo of the code.</p>
[[PROMO:vpnmenace_en:en-scam]]""",
faq=[("How can I tell if a QR code is a scam?","Check whether it is stuck over another code, then read the address your phone shows before opening it."),
("Can scanning a QR code hack my phone?","Scanning only opens a link. The danger is what you do next: entering details, paying or installing an app."),
("Does a VPN protect against fake QR codes?","Not fully. Some block known malicious sites, but vigilance remains the real protection.")]),

dict(slug="sms-qr-code", fr="qr-code-sms", type="sms", cap="Text us", nav="SMS QR code",
title="Free SMS QR code: a ready-to-send text message",
desc="Create a free SMS QR code: people scan it and a text message to your number opens, pre-filled. No sign-up, never expires.",
h1="SMS QR code: a text ready to send in one scan",
lead="Enter a phone number and a message. Scanning opens the messaging app with everything filled in.",
body="""<h2>What it is for</h2>
<ul><li>Contests and keyword sign-ups ("Text JOIN to...").</li>
<li>Quick contact for tradespeople, taxis and deliveries.</li>
<li>Feedback or support requests by text.</li></ul>
<h2>Tips</h2>
<p>Use the international format for the number, keep the message short, and test on both iPhone and Android before printing.</p>""",
faq=[("Is the text sent automatically?","No. The person still taps Send, so nothing goes out without their agreement."),
("Does it work on iPhone and Android?","Yes, both open the messaging app with the number and message filled in."),
("Is it free?","Yes, with no account and no expiry.")]),

dict(slug="qr-code-scanner", fr="scanner-qr-code", outil="verif", type="url", cap="", nav="Scan a QR code online",
verif=dict(titre="Scan a QR code online", intro="With your phone or computer camera, or from an image or screenshot. You see what the code contains before you open it.", scan="Scan with the camera", photo="Read an image or screenshot", ou="or paste a link to check it"),
title="Scan a QR code online for free, no app needed",
desc="Free online QR code reader: scan with your camera or read an image or screenshot, no app. Nothing is uploaded.",
h1="Scan a QR code online, no app needed",
lead="A free QR code reader that works in your browser, on phone and computer. Use the camera, or upload an image: handy for a code you got by email, on a screenshot or in a PDF.",
body="""<h2>How it works</h2>
<p>Two ways to read a QR code with this tool:</p>
<ul><li><b>With the camera</b>: tap "Scan with the camera", allow camera access when your browser asks, then point at the code. On a computer, the webcam works.</li>
<li><b>With an image</b>: tap "Read an image" and pick a photo, a screenshot or a saved image. This is the answer when the QR code is shown on the very screen you are using.</li></ul>
<p>The content appears right away: a link, a Wi-Fi network, a contact card, an email, a phone number or plain text. For a link, you see the full address and any warning signs <b>before</b> you open anything.</p>
<h2>Nothing is uploaded</h2>
<p>Reading happens in your browser. The camera feed and the images you choose never leave your device: they are not sent to us and not stored. You can safely read the QR code on a ticket, an invoice or a personal document.</p>
<h2>When an online reader helps</h2>
<ul><li><b>The QR code is on your own screen</b>: in an email, a text message, a website or a PDF. Take a screenshot and upload it here.</li>
<li><b>You are on a computer</b>: most computers have no built-in QR reader. With the webcam or an image, this tool fills the gap.</li>
<li><b>Your phone can't read it</b>: an older model, a camera app that doesn't detect codes, or a code on a flickering screen.</li>
<li><b>You want to check before opening</b>: a code stuck on a parking meter, a poster, or sent by a stranger. Our <a href="/en/qr-code-scam/">QR code scam</a> page explains the most common traps.</li></ul>
<h2>The code won't read?</h2>
<ul><li><b>With the camera</b>: step back so the whole code is visible with a margin around it, avoid glare, and hold still for a second or two.</li>
<li><b>With an image</b>: crop around the code if the image is large or shows several codes. A sharp screenshot works better than a photo of a screen.</li>
<li><b>The camera won't open</b>: your browser may have blocked access. Allow the camera for this site in your browser settings, or upload an image instead.</li>
<li><b>The code is damaged</b>: a QR code can survive part of it being hidden or worn, but only up to a point. If nothing works, ask whoever shared it for the link.</li></ul>
<h2>On a phone, the camera is often enough</h2>
<p>On iPhone and most recent Android phones, the camera reads QR codes without an app. We cover the settings and shortcuts in our guide <a href="/en/guides/how-to-scan-a-qr-code/">How to scan a QR code</a>. This online reader is for everything your camera can't point at.</p>
<h2>Need to make a QR code?</h2>
<p>Our <a href="/en/">free QR code generator</a> makes static codes that never expire, with no account: link, Wi-Fi, contact, PDF, with your colors, logo and a caption. Always test your code with this reader and two phones before printing.</p>""",
faq=[("How do I scan a QR code without an app?","Use your phone's camera, or this online reader: it works in the browser with your camera or from an image."),
("How do I read a QR code from a screenshot?",'Upload the screenshot with "Read an image". The content of the code appears right away.'),
("Can I scan a QR code on a computer?","Yes: with the webcam, or by uploading an image of the code. It all happens in the browser, nothing to install."),
("Are my images uploaded to a server?","No. Reading happens in your browser: the image never leaves your device and is not stored.")]),
]

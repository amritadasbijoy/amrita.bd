#!/usr/bin/env python3
"""Builds the service, app and case study pages.

Run from the repo root:  python3 tools/build_pages.py
Each page is plain HTML written next to index.html. Edit the PAGES data below
and run again; never edit the generated files by hand.
"""
import html
import json

SITE = "https://amrita.bd"
VER = "20261201k"          # bump when css/style.css or js/pages.js changes
TODAY = "2026-12-01"
PERSON = {"@id": SITE + "/#person"}

# ---------------------------------------------------------------- videos ---
VIDEOS = {
    "eventpro1": ("LUqFVja1w7Y", "Software Tutorial with Motion Graphics", "EventPro, Getting Started. Full edit from the client's voiceover.", "PT3M25S"),
    "eventpro2": ("MBXLzCSGA_c", "Software Settings Walkthrough", "EventPro, second tutorial in the series.", "PT7M45S"),
    "eventpro3": ("t1ZZisa_3Ro", "Instagram Reel for a SaaS App", "EventPro drink calculator feature, cut for social.", "PT0M42S"),
    "nto1": ("_rlXTMBWiqI", "App How-To Video for Athletes", "No Time Out, creating an account and building a profile.", "PT6M18S"),
    "nto2": ("u3hojbhY16I", "App How-To Video for Recruiters", "No Time Out, the companion video for recruiters and scouts.", "PT5M54S"),
    "rinvo": ("1BObh-i4xcw", "SaaS Screencast Tutorial with AI Voiceover", "Rinvo AI, the Build section of the user panel.", "PT6M23S"),
    "course": ("e6wtYdzCVvs", "Talking-Head Course Lesson", "A sample lesson edit with workbook pages, zooms and highlights.", "PT5M23S"),
}


def video_fig(key):
    vid, title, cap, _ = VIDEOS[key]
    return f'''        <figure class="video-item">
          <a class="yt-facade" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener noreferrer"
             data-video="{vid}" aria-label="Play: {html.escape(title)}">
            <img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy" decoding="async">
            <span class="work-play" aria-hidden="true"></span>
          </a>
          <figcaption><strong>{html.escape(title)}</strong><span>{html.escape(cap)}</span></figcaption>
        </figure>'''


def videos_section(keys, heading, sub, alt=True):
    figs = "\n".join(video_fig(k) for k in keys)
    return f'''  <section class="section{' section-alt' if alt else ''}">
    <div class="container">
      <div class="section-head">
        <h2>{heading}</h2>
        <p class="section-sub">{sub}</p>
      </div>
      <div class="grid video-grid">
{figs}
      </div>
    </div>
  </section>'''


def video_schema(keys):
    out = []
    for k in keys:
        vid, title, cap, dur = VIDEOS[k]
        out.append({
            "@type": "VideoObject", "name": title, "description": cap,
            "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
            "uploadDate": "2026-11-30T10:00:00-08:00", "duration": dur,
            "embedUrl": f"https://www.youtube-nocookie.com/embed/{vid}",
            "contentUrl": f"https://www.youtube.com/watch?v={vid}", "creator": PERSON,
        })
    return out


# ---------------------------------------------------------- small helpers ---
def prose(body, alt=False):
    return f'''  <section class="section{' section-alt' if alt else ''}">
    <div class="container prose">
{body}
    </div>
  </section>'''


def bullets(items):
    lis = "\n".join(f"        <li>{i}</li>" for i in items)
    return f'      <ul class="legal-list">\n{lis}\n      </ul>'


def facts(items, alt=True):
    cells = "\n".join(f'        <div class="fact"><strong>{a}</strong><span>{b}</span></div>' for a, b in items)
    return f'''  <section class="section{' section-alt' if alt else ''}">
    <div class="container">
      <div class="grid fact-grid">
{cells}
      </div>
    </div>
  </section>'''


PROCESS = bullets([
    "<strong>Brief and footage intake.</strong> You send the raw recordings, any brand assets and a short note on the goal of the video.",
    "<strong>Project setup and sync.</strong> Screen, camera and audio tracks are lined up before any cutting starts.",
    "<strong>Rough cut and lesson structure.</strong> Mistakes, retakes and dead air come out, and the video is shaped into clear sections.",
    "<strong>Audio cleanup.</strong> Noise reduction, filler-word and silence removal, and loudness matched across the whole video.",
    "<strong>Screen clarity pass.</strong> Zooms, highlights and callouts so viewers can always see what is being clicked.",
    "<strong>Branding, graphics and captions.</strong> Intro and outro, lower thirds, section cards and subtitles.",
    "<strong>Review, revisions and delivery.</strong> You review a draft, I apply your notes, and you get the final export.",
])

PRICING = '''      <h2>Pricing</h2>
      <p>Two ways to work. <strong>Hourly at $30/hr</strong>, billed on actual editing time, which suits projects
        where the scope may change. Or a <strong>fixed price</strong> agreed before we start, once I have seen
        the footage and know what it needs. The minimum order is $25.</p>
      <p>The delivery date is confirmed together with the quote, before any work starts. I am happy to sign an
        NDA before you send confidential material.</p>'''

# ----------------------------------------------------------------- pages ---
SERVICES = [
    ("camtasia-video-editing.html", "Camtasia Video Editing"),
    ("online-course-video-editing.html", "Online Course Video Editing"),
    ("software-tutorial-videos.html", "Software Tutorial Videos"),
]
APPS = [
    ("indian-visa-form-helper.html", "Indian Visa Form Helper"),
    ("coreglance.html", "CoreGlance"),
    ("sms-bridge.html", "SMS Bridge"),
    ("polish-writer.html", "Polish Writer"),
]
CASES = [
    ("case-study-eventpro-tutorials.html", "EventPro tutorial series"),
    ("case-study-no-time-out.html", "No Time Out how-to videos"),
    ("case-study-rinvo-ai.html", "Rinvo AI screencast"),
]

PAGES = []


def add(**kw):
    PAGES.append(kw)


# ---- services --------------------------------------------------------------
add(
    file="camtasia-video-editing.html", kind="service", crumb=("Video Editing", "index.html#services"),
    title="Camtasia Video Editing Service | Amrita Chandra Das",
    desc="Camtasia video editing for tutorials, online courses and software demos: clean cuts, zooms, callouts, clear audio and captions. From $30/hr or a fixed quote.",
    eyebrow="Service", h1="Camtasia video editing for tutorials, courses and software demos",
    lead="Camtasia is my main tool and has been since 2017. Send me your raw screen recordings and I return a clear, well-paced video that people can follow from the first click to the last.",
    cta=("Get a free quote", "index.html#order-form"), cta2=("See samples", "index.html#portfolio"),
    service=("Camtasia video editing", "Camtasia screencast editing for software tutorials, online course lessons and training videos."),
    videos=["eventpro1", "eventpro2", "nto1", "course"],
    body=[
        facts([("Since 2017", "Editing screencasts and course videos professionally."),
               ("147+ jobs", "Completed across Upwork, Fiverr and direct clients."),
               ("Top Rated Plus", "On Upwork, with 3,000+ tracked hours.")]),
        prose(f'''      <h2>What a Camtasia edit includes</h2>
      <p>A screen recording is rarely ready to publish. The cursor wanders, there are pauses while a page
        loads, and the important button is a small target on a large screen. The edit fixes those things so
        the viewer only sees what helps them learn.</p>
{bullets([
    "Mistakes, retakes, long pauses and loading time cut out",
    "Zooms and pans that follow the action, so small interface details are easy to see",
    "Callouts, highlights and cursor smoothing on the steps that matter",
    "Noise reduction, filler-word removal and even loudness from start to finish",
    "Intro and outro, lower thirds and section cards in your brand colours",
    "Captions and subtitles",
    "A lesson structure with clear chapters, so a long recording becomes easy to follow",
    "Final export sized for your platform: Udemy, an LMS, YouTube or your own site",
])}
      <h2>Who this is for</h2>
      <p>Most of my Camtasia work is for course creators, SaaS teams and trainers. A large share of it comes
        from clients who have been sending me footage for years, so I am used to learning a product once and
        then keeping a whole series consistent.</p>
      <p>If your project is a full course, see <a href="online-course-video-editing.html">online course video
        editing</a>. If you need the script, screen capture and voiceover made for you as well, see
        <a href="software-tutorial-videos.html">software tutorial videos</a>.</p>'''),
        "VIDEOS:Camtasia editing samples|Recent tutorial and course edits. Click one to watch it here.",
        prose(f'''      <h2>How the edit runs</h2>
{PROCESS}
{PRICING}
      <h2>What I need from you</h2>
      <p>Your raw footage (screen recording, Zoom call or camera file), any brand assets such as a logo or an
        existing intro and outro, and a short note on the tone and goal of the video. Read more about how this
        played out on a real series in the <a href="case-study-eventpro-tutorials.html">EventPro case study</a>.</p>'''),
    ],
)

add(
    file="online-course-video-editing.html", kind="service", crumb=("Video Editing", "index.html#services"),
    title="Online Course & Udemy Video Editing | Amrita Chandra Das",
    desc="Online course video editing for Udemy and LMS platforms: lesson structure, slide and voiceover sync, clean audio and captions, in one consistent template.",
    eyebrow="Service", h1="Online course and Udemy video editing",
    lead="A course is judged lesson after lesson. I edit each one for clean pacing and clear audio, and keep the whole course looking and sounding like one product.",
    cta=("Get a free quote", "index.html#order-form"), cta2=("See samples", "index.html#portfolio"),
    service=("Online course video editing", "Lesson-by-lesson video editing for Udemy courses, LMS modules and training programmes."),
    videos=["course", "eventpro2"],
    body=[
        facts([("One template", "Every lesson matches: titles, colours, pacing and sound."),
               ("Built for learning", "Edits that support the teaching instead of decorating it."),
               ("Long-form ready", "Comfortable with long lessons and large batches of footage.")]),
        prose(f'''      <h2>What course editing covers</h2>
      <p>Educational video has a specific job. Someone has to still be watching at minute forty, and they
        have to come away understanding the topic. So I edit for structure first and polish second.</p>
{bullets([
    "Lesson and chapter structuring, so each video has one clear purpose",
    "Talking-head editing, including green screen",
    "Slides or workbook pages synced to the voiceover",
    "Zooms, arrows and highlights added at the moment each point is spoken",
    "Noise reduction, filler-word and silence removal, and matched loudness across all lessons",
    "Captions and subtitles",
    "AI voiceover and AI avatar footage edited in, when your course uses them",
    "Exports that meet the requirements of Udemy or your LMS",
])}
      <h2>Keeping a whole course consistent</h2>
      <p>The first lesson sets the template: the title style, where the speaker sits, how highlights look and
        how loud the audio is. Once you approve it, every later lesson follows the same template. That is what
        makes a course feel professionally produced, and it also makes later lessons faster to turn around.</p>
      <p>Recording software walkthroughs for your course? That part is covered in
        <a href="camtasia-video-editing.html">Camtasia video editing</a>.</p>'''),
        "VIDEOS:Course editing samples|A talking-head lesson with workbook pages, and a long-form software lesson.",
        prose(f'''      <h2>How the edit runs</h2>
{PROCESS}
{PRICING}'''),
    ],
)

add(
    file="software-tutorial-videos.html", kind="service", crumb=("Video Editing", "index.html#services"),
    title="Software Tutorial & SaaS Demo Videos | Amrita Chandra Das",
    desc="Software tutorial and SaaS demo videos made end to end: script, screen capture, voiceover, motion graphics and edit. Onboarding and how-to videos for apps.",
    eyebrow="Service", h1="Software tutorial and SaaS demo videos, made end to end",
    lead="You have a product and no time to record it. I write the script from the real product steps, capture the screens, add the voiceover and deliver a finished how-to video.",
    cta=("Get a free quote", "index.html#order-form"), cta2=("Read a case study", "case-study-rinvo-ai.html"),
    service=("Software tutorial and SaaS demo video production", "End-to-end production of onboarding, how-to and feature demo videos for software products."),
    videos=["rinvo", "nto1", "nto2", "eventpro1"],
    body=[
        facts([("Script to export", "One person handles the script, capture, voice and edit."),
               ("Built in sections", "Single sections can be updated later when the product changes."),
               ("Private data kept out", "Screens are captured with demo data or rebuilt clean.")]),
        prose(f'''      <h2>What I can take off your hands</h2>
{bullets([
    "<strong>Script</strong> written from the actual steps in your product, not from a feature list",
    "<strong>Screen capture</strong> section by section, using demo data so no customer information appears",
    "<strong>Voiceover</strong>: I clean up yours, or produce an AI voiceover in the accent you want",
    "<strong>Zooms and highlights</strong> timed to each sentence of the narration",
    "<strong>Animated slides and section cards</strong> in your brand colours and fonts",
    "<strong>Logo intro and outro</strong> with sound design",
    "<strong>Short social cuts</strong> of a single feature for Instagram, TikTok or Shorts",
])}
      <h2>Why I build tutorials in sections</h2>
      <p>Software changes. A tutorial recorded as one long take has to be redone when a single screen is
        redesigned. I build each tutorial as separate sections joined into one video, so when a feature
        changes only that section is re-recorded.</p>
      <h2>A developer's eye on your product</h2>
      <p>I also <a href="apps.html">build apps and tools</a> myself, so I understand a product quickly and can
        usually tell which steps a new user will trip over. That shows up in the script.</p>
      <p>Already have the recordings and only need the edit? See
        <a href="camtasia-video-editing.html">Camtasia video editing</a>.</p>'''),
        "VIDEOS:Tutorial and demo samples|Onboarding and how-to videos made for real products.",
        prose(f'''      <h2>Case studies</h2>
      <p>Three of these projects are written up in more detail:
        <a href="case-study-rinvo-ai.html">Rinvo AI</a>,
        <a href="case-study-no-time-out.html">No Time Out</a> and
        <a href="case-study-eventpro-tutorials.html">EventPro</a>.</p>
{PRICING}'''),
    ],
)

# ---- apps ------------------------------------------------------------------
add(
    file="indian-visa-form-helper.html", kind="app", crumb=("Apps &amp; Tools", "apps.html"),
    title="Indian Visa Form Helper: Chrome Extension | Amrita Chandra Das",
    desc="Indian Visa Form Helper is a free Chrome extension that fills the Indian visa application for Bangladesh from saved details, with passport scanning.",
    eyebrow="Chrome extension", h1="Indian Visa Form Helper – Bangladesh",
    lead="A free Chrome extension that fills the official Indian visa application from saved applicant details, for Tourist and Medical visas at all five Indian missions in Bangladesh.",
    cta=("Install from the Chrome Web Store", "https://chromewebstore.google.com/detail/janilojppmedlpmlkheleblglanlmfpe"),
    cta2=("Source on GitHub", "https://github.com/amritadasbijoy/indian-visa-form-helper"),
    app=("Indian Visa Form Helper – Bangladesh", "BrowserApplication", "Chrome, Edge, Brave",
         "https://chromewebstore.google.com/detail/janilojppmedlpmlkheleblglanlmfpe"),
    body=[
        prose('''      <figure class="shot">
        <img src="assets/apps/indian-visa-form-helper.webp" alt="Indian Visa Form Helper start screen in the Chrome side panel" width="1100" height="688" loading="lazy" decoding="async">
        <figcaption>The start screen, as shown on the Chrome Web Store.</figcaption>
      </figure>''', alt=True),
        prose(f'''      <h2>The problem it solves</h2>
      <p>The Indian visa application is long, and it has to be typed again for every applicant. A family of
        four means four forms. One wrong passport digit can stop an application half-way, after the captcha
        has already been used. Agencies fill dozens of these a day.</p>
      <h2>What it does</h2>
{bullets([
    "<strong>Fills every page of the application</strong>: personal and passport details, address, family, visa details, references, place of stay, and the photo and document upload",
    "<strong>Passport scan</strong>: drop in a photo or PDF of the passport and the details are read by OCR. The passport number and dates are verified against the passport's own check digits",
    "<strong>Pre-flight check</strong> before starting, so a captcha is never spent on an application that would stop half-way",
    "<strong>Free hotel search by city</strong>, with real phone numbers, for the place-of-stay section",
    "<strong>Families and agencies</strong>: an applicant list, saved family addresses, a queue for people travelling together, and the final application PDF kept with each applicant",
    "<strong>English and Bangla</strong> interface, with updates installed automatically from the store",
])}
      <h2>What it deliberately does not do</h2>
      <p>The applicant types the captcha and clicks the final confirmation themselves. Those steps are never
        automated. The extension is unofficial and is not made by or linked to the Government of India.</p>
      <h2>How it is built</h2>
      <p>A Manifest V3 Chrome extension written in JavaScript, with a small Node.js helper server for passport
        OCR and hotel search. OCR runs either on the server or fully offline in the browser with Tesseract.js.
        I designed, built, tested and published it, and I maintain the store listing and the server.</p>'''),
    ],
)

add(
    file="coreglance.html", kind="app", crumb=("Apps &amp; Tools", "apps.html"),
    title="CoreGlance: Mac Menu Bar System Monitor | Amrita Chandra Das",
    desc="CoreGlance is a free, open-source menu bar system monitor for Apple Silicon Macs: CPU, memory, GPU, network, disk and battery. Built in Swift.",
    eyebrow="Mac app · Free and open source", h1="CoreGlance: a lightweight system monitor for the Mac menu bar",
    lead="CoreGlance sits in your menu bar and shows how your Mac is doing. One click opens CPU, memory, GPU, temperature, network speed, disk and battery.",
    cta=("Download from GitHub", "https://github.com/amritadasbijoy/CoreGlance/releases/latest"),
    cta2=("View the source", "https://github.com/amritadasbijoy/CoreGlance"),
    app=("CoreGlance", "UtilitiesApplication", "macOS 14 or later", "https://github.com/amritadasbijoy/CoreGlance"),
    body=[
        f'''  <section class="section section-alt">
    <div class="container split">
      <div class="prose">
        <h2>Why I built it</h2>
        <p>Video editing pushes a Mac hard. I wanted to see at a glance whether an export was using the
          processor or waiting on the disk, without opening a heavy monitoring app that slows down the very
          machine it is watching.</p>
        <h2>What it shows</h2>
{bullets([
    "CPU load, memory in use and GPU activity",
    "Temperature (optional)",
    "Network speed, and an internet usage page",
    "Disk space and battery state",
    "The top processes, if you want them",
    "Alerts when something needs attention",
])}
        <h2>Light and private by design</h2>
{bullets([
    "<strong>Light</strong>: about 1–2% of one CPU core and 20–40 MB of memory",
    "<strong>Private</strong>: no analytics, no account and no tracking. The only network request is an optional once-a-day check for a new version",
    "<strong>Small</strong>: about 2,300 lines of code and no third-party dependencies",
    "<strong>Free</strong>: open source under the MIT licence",
])}
      </div>
      <figure class="shot shot-tall">
        <img src="assets/apps/coreglance.webp" alt="The CoreGlance popup showing CPU, memory, GPU, temperature, network, disk and battery" width="520" height="1281" loading="lazy" decoding="async">
        <figcaption>The CoreGlance popup.</figcaption>
      </figure>
    </div>
  </section>''',
        prose('''      <h2>How it is built</h2>
      <p>Written in Swift and SwiftUI for Apple Silicon Macs (M1 and later) running macOS 14 or later. It has
        automated tests, and a GitHub Actions workflow that runs the tests, builds the app and publishes each
        release. It can be installed from the download, with Homebrew, or built from source.</p>'''),
    ],
)

add(
    file="sms-bridge.html", kind="app", crumb=("Apps &amp; Tools", "apps.html"),
    title="SMS Bridge: Read Android SMS on Your Computer | Amrita Chandra Das",
    desc="SMS Bridge shows your Android phone's text messages in a browser, end-to-end encrypted. Like WhatsApp Web for SMS: Android app, server and web app.",
    eyebrow="Android app · Server · Web app", h1="SMS Bridge: read your Android phone's SMS on any computer",
    lead="It works like WhatsApp Web, but for text messages. Open the website, scan a QR code with the app, and new SMS appear in the browser the moment the phone receives them.",
    cta=("Open SMS Bridge", "https://sms.techistbd.com"),
    cta2=("Source on GitHub", "https://github.com/amritadasbijoy/sms-bridge"),
    app=("SMS Bridge", "CommunicationApplication", "Android 8.0 or newer, Web", "https://sms.techistbd.com"),
    body=[
        prose('''      <figure class="shot">
        <img src="assets/apps/sms-bridge.webp" alt="SMS Bridge messages shown in a web browser" width="1100" height="838" loading="lazy" decoding="async">
        <figcaption>Messages in the browser.</figcaption>
      </figure>''', alt=True),
        prose(f'''      <h2>The problem it solves</h2>
      <p>Login codes and bank alerts arrive by SMS on a phone that is across the room, or in another city.
        SMS Bridge puts those messages in front of you on the computer you are already using.</p>
      <h2>What it does</h2>
{bullets([
    "<strong>One-scan linking</strong>: scan the QR code or type an 8-digit code. No account is needed to start",
    "<strong>Consent first</strong>: the phone asks before a computer can read anything, what to share (the last 7 days, 30 days or everything), and when to unlink automatically",
    "<strong>Live messages</strong>: new SMS arrive within seconds, with desktop alerts",
    "<strong>Several phones in one place</strong>: a tab per phone, with SIM 1 and SIM 2 labels on dual-SIM phones",
    "<strong>One-tap codes</strong>: a Copy button on one-time-code messages",
    "<strong>On the phone</strong>: a private local archive, encrypted backup and restore, and phone-to-phone transfer over Wi-Fi",
    "<strong>In-app updates</strong> for the directly distributed app",
])}
      <h2>Security</h2>
      <p>Messages are end-to-end encrypted between the phone and the browser, so the server passes them along
        without being able to read them. Removing a phone also deletes its messages from the server.</p>
      <h2>How it is built</h2>
      <p>Three parts that I built and run: an Android app written in Kotlin, a self-hosted backend, and a web
        app built with Next.js and React. It is deployed with Docker on my own server.</p>'''),
    ],
)

add(
    file="polish-writer.html", kind="app", crumb=("Apps &amp; Tools", "apps.html"),
    title="Polish Writer: AI Proofreading in Every Mac App | Amrita Chandra Das",
    desc="Polish Writer brings Grammarly-style proofreading and rewriting to every Mac app using your own AI API key. Free and open source, built by Amrita Chandra Das.",
    eyebrow="Mac app · AI writing tool", h1="Polish Writer: proofreading and rewriting in every Mac app",
    lead="Select text anywhere on your Mac, press a shortcut and fix it in place. It uses your own AI API key, so there is no subscription and no account.",
    cta=("Get it on GitHub", "https://github.com/amritadasbijoy/polish-writer"),
    cta2=("All Apps &amp; Tools", "apps.html"),
    app=("Polish Writer", "ProductivityApplication", "macOS", "https://github.com/amritadasbijoy/polish-writer"),
    body=[
        prose(f'''      <h2>Why I built it</h2>
      <p>I write to clients all day, in English, which is not my first language. Writing tools that run in the
        browser stop working the moment you switch to Slack, Mail or a desktop app. I wanted one shortcut that
        works everywhere.</p>
      <h2>What it does</h2>
{bullets([
    "<strong>Fix mistakes</strong>: a small popup under your selection with each mistake underlined. Click one to see the fix and a short reason, then accept or dismiss it",
    "<strong>Rewrite</strong> in simple, clear, professional wording. A short line gets three versions to pick from",
    "<strong>Shorter</strong> and <strong>Friendlier</strong>, one click each",
    "<strong>Any language to English</strong>: write in your own language and get natural English",
    "<strong>Write a reply</strong>: select a client's message and get three ready replies in your voice",
    "<strong>Knows where you are writing</strong>: short replies in chat apps, greeting and sign-off kept in email",
    "<strong>Ignore list</strong>, so names and brand words are never flagged",
])}
      <h2>Your key, your choice of AI</h2>
      <p>Polish Writer works with any OpenAI-compatible API, including OpenAI, DeepSeek, OpenRouter and Groq,
        or a local model running in Ollama. You pay the AI provider directly for what you use.</p>
      <h2>How it is built</h2>
      <p>It runs on Hammerspoon and is written in Lua, lives in the menu bar and starts when you log in. It is
        free and open source under the MIT licence.</p>''', alt=True),
    ],
)

# ---- case studies ----------------------------------------------------------
add(
    file="case-study-eventpro-tutorials.html", kind="case", crumb=("Portfolio", "index.html#portfolio"),
    title="Case Study: EventPro Software Tutorial Series | Amrita Chandra Das",
    desc="How I edited the onboarding tutorial series for EventPro, a web app for event businesses: voiceover clean-up, rebuilt screens and motion graphics.",
    eyebrow="Case study", h1="EventPro: an onboarding tutorial series from the client's voiceover",
    lead="EventPro is a web app for bartending and event businesses. They had the voiceovers recorded and needed a tutorial series that new customers could follow on their own.",
    cta=("Start a similar project", "index.html#order-form"), cta2=("Camtasia editing service", "camtasia-video-editing.html"),
    videos=["eventpro1", "eventpro2", "eventpro3"],
    body=[
        facts([("Client", "EventPro, a web app for bartending and event businesses."),
               ("What I did", "Full edit from the client's voiceover, across a tutorial series."),
               ("Tools", "Camtasia, HTML/CSS motion graphics and FFmpeg.")]),
        prose(f'''      <h2>The brief</h2>
      <p>The first video was the "Getting Started" tutorial, the one every new customer watches. It had to be
        clear, on-brand and free of any real customer data on screen.</p>
      <h2>How I approached it</h2>
{bullets([
    "<strong>Audio first.</strong> I cleaned and tightened the voiceover before touching the picture, so every later step is timed to the final narration",
    "<strong>Screens rebuilt, not just recorded.</strong> I captured each screen step and rebuilt the screens so they are sharp and contain no private data",
    "<strong>Every click synced to the voice.</strong> Each click and highlight lands on the word that describes it",
    "<strong>Motion graphics in the brand colours.</strong> Animated section cards, a recap and an outro matched to the logo",
])}
      <h2>Turning one video into a series</h2>
      <p>The client approved the first tutorial as the final version. I then used it as the template for the
        second tutorial, which covers every settings section, so the series looks consistent. Each stage was
        reviewed before the next one started: audio, then screens, then sync and motion graphics.</p>
      <h2>A social cut from the same material</h2>
      <p>For EventPro's drink calculator I edited the client's talking-head opening into a short feature reel
        for Instagram, with the screen steps rebuilt in the tutorial style, captions, sound effects and music
        ducked under the voice.</p>'''),
        "VIDEOS:The videos|The first tutorial, the settings walkthrough and the feature reel.",
    ],
)

add(
    file="case-study-no-time-out.html", kind="case", crumb=("Portfolio", "index.html#portfolio"),
    title="Case Study: No Time Out App How-To Videos | Amrita Chandra Das",
    desc="How I produced the how-to videos for the No Time Out sports recruiting dashboard: script, screencast, AI voiceover and animated slides in one brand template.",
    eyebrow="Case study", h1="No Time Out: how-to videos for a sports recruiting app",
    lead="No Time Out is a sports recruiting dashboard. It has two kinds of users, athletes and recruiters, and each needed a video showing them how to get started.",
    cta=("Start a similar project", "index.html#order-form"), cta2=("Software tutorial service", "software-tutorial-videos.html"),
    videos=["nto1", "nto2"],
    body=[
        facts([("Client", "No Time Out, a sports recruiting dashboard."),
               ("What I did", "Script, screencast, AI voiceover, animated slides and logo intro."),
               ("Tools", "Camtasia, AI voiceover and HTML/CSS motion graphics.")]),
        prose(f'''      <h2>The brief</h2>
      <p>Two audiences, one product. Athletes need to create an account and build a profile. Recruiters and
        scouts need to find those athletes. The videos had to look like one set.</p>
      <h2>How I approached it</h2>
{bullets([
    "<strong>Script from the real steps.</strong> I wrote the script by going through the actual sign-up flow, not from a feature list",
    "<strong>Screen recording with demo data</strong>, so no real athlete's details appear",
    "<strong>AI voiceover</strong> in an American accent, to match the audience",
    "<strong>Animated slides</strong> in the brand colours and fonts",
    "<strong>A logo intro</strong> with sound design",
])}
      <h2>One template, two videos</h2>
      <p>The recruiter video uses the same brand template as the athlete video, so the whole set looks like
        one series. When the client adds a third audience, the template is already there.</p>'''),
        "VIDEOS:The videos|The athlete video and the companion video for recruiters.",
    ],
)

add(
    file="case-study-rinvo-ai.html", kind="case", crumb=("Portfolio", "index.html#portfolio"),
    title="Case Study: Rinvo AI SaaS Screencast Tutorial | Amrita Chandra Das",
    desc="How I made a screencast tutorial for Rinvo AI, a voice-agent platform: script, screen capture, AI voiceover and edit, built in seven updatable sections.",
    eyebrow="Case study", h1="Rinvo AI: a SaaS screencast tutorial built to be updated",
    lead="Rinvo AI is a voice-agent platform. The tutorial had to walk a new user through the whole user panel: dashboard, campaigns, agents, prompt templates, the guided wizard, knowledge base and voices.",
    cta=("Start a similar project", "index.html#order-form"), cta2=("Software tutorial service", "software-tutorial-videos.html"),
    videos=["rinvo"],
    body=[
        facts([("Client", "Rinvo AI, a voice-agent platform."),
               ("What I did", "Script, screen capture, AI voiceover and the full edit."),
               ("Tools", "Screen capture, AI voice, HTML/CSS motion graphics and FFmpeg.")]),
        prose(f'''      <h2>The brief</h2>
      <p>The client had the product and no recordings. Everything from the script onward was mine to make.</p>
      <h2>How I approached it</h2>
{bullets([
    "<strong>Script from the real product steps.</strong> I went through the user panel myself and wrote the script from what a new user actually does",
    "<strong>Screen capture section by section</strong>, one area of the product at a time",
    "<strong>AI narration</strong> produced from the finished script",
    "<strong>Zooms and highlights timed to each sentence</strong>, so the picture always shows what the voice is describing",
])}
      <h2>Built as seven sections</h2>
      <p>A young SaaS product changes often. I built the tutorial as seven sections joined into one video.
        When one part of the product is redesigned, only that section needs to be captured again, and the
        rest of the video stays as it is.</p>'''),
        "VIDEOS:The video|The Build section of the Rinvo AI user panel.",
    ],
)


# ------------------------------------------------------------- rendering ---
def footer_more(prefix=""):
    def col(title, items):
        links = "\n".join(f'      <a href="{prefix}{f}">{n}</a>' for f, n in items)
        return f'    <div>\n      <h3>{title}</h3>\n{links}\n    </div>'
    return ('  <div class="container footer-more">\n' + col("Services", SERVICES) + "\n" +
            col("Apps &amp; Tools", APPS + [("apps.html", "All apps and tools")]) + "\n" +
            col("Case studies", CASES) + "\n  </div>")


def related(page):
    if page["kind"] == "service":
        items = [(f, n, "Service") for f, n in SERVICES if f != page["file"]] + [(CASES[0][0], CASES[0][1], "Case study")]
    elif page["kind"] == "app":
        items = [(f, n, "App") for f, n in APPS if f != page["file"]]
    else:
        items = [(f, n, "Case study") for f, n in CASES if f != page["file"]] + [(SERVICES[2][0], SERVICES[2][1], "Service")]
    cards = "\n".join(f'''        <a class="card related-card" href="{f}">
          <span class="app-kind">{k}</span>
          <strong>{n}</strong>
          <span class="more">Read more &rarr;</span>
        </a>''' for f, n, k in items[:3])
    return f'''  <section class="section">
    <div class="container">
      <div class="section-head">
        <h2>Related</h2>
      </div>
      <div class="grid related-grid">
{cards}
      </div>
    </div>
  </section>'''


def schema(page):
    url = f"{SITE}/{page['file']}"
    plain_title = html.unescape(page["title"])
    crumb_name, crumb_href = page["crumb"]
    graph = [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": plain_title,
         "description": page["desc"], "isPartOf": {"@id": SITE + "/#website"}, "about": PERSON,
         "inLanguage": "en-US", "datePublished": TODAY, "dateModified": TODAY},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": html.unescape(crumb_name), "item": f"{SITE}/{crumb_href}"},
            {"@type": "ListItem", "position": 3, "name": html.unescape(page["h1"]), "item": url},
        ]},
    ]
    if page.get("service"):
        name, d = page["service"]
        graph.append({"@type": "Service", "name": name, "serviceType": name, "description": d,
                      "provider": PERSON, "areaServed": "Worldwide", "url": url,
                      "offers": {"@type": "Offer", "priceSpecification": {
                          "@type": "UnitPriceSpecification", "price": "30.00", "priceCurrency": "USD", "unitCode": "HUR"}}})
    if page.get("app"):
        name, cat, os_, link = page["app"]
        graph.append({"@type": "SoftwareApplication", "name": name, "description": page["desc"],
                      "applicationCategory": cat, "operatingSystem": os_, "url": link,
                      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": PERSON})
    if page["kind"] == "case":
        graph.append({"@type": "Article", "headline": html.unescape(page["h1"]), "description": page["desc"],
                      "author": PERSON, "publisher": PERSON, "datePublished": TODAY, "dateModified": TODAY,
                      "mainEntityOfPage": {"@id": url + "#page"},
                      "image": f"https://i.ytimg.com/vi/{VIDEOS[page['videos'][0]][0]}/hqdefault.jpg"})
    graph += video_schema(page.get("videos", []))
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)


def link_attrs(href):
    return ' target="_blank" rel="noopener noreferrer"' if href.startswith("http") else ""


def render(page):
    url = f"{SITE}/{page['file']}"
    crumb_name, crumb_href = page["crumb"]
    body = []
    for part in page["body"]:
        if part.startswith("VIDEOS:"):
            heading, sub = part[7:].split("|")
            body.append(videos_section(page["videos"], heading, sub))
        else:
            body.append(part)
    cta, cta_href = page["cta"]
    cta2, cta2_href = page["cta2"]
    e = lambda t: html.escape(html.unescape(t), quote=True)
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>{page["title"].replace("&", "&amp;").replace("&amp;amp;", "&amp;")}</title>
<meta name="description" content="{e(page["desc"])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="Amrita Chandra Das">
<meta name="theme-color" content="#1c1917">

<meta property="og:type" content="{'article' if page['kind'] == 'case' else 'website'}">
<meta property="og:site_name" content="Amrita Chandra Das">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(page["title"])}">
<meta property="og:description" content="{e(page["desc"])}">
<meta property="og:image" content="{SITE}/assets/og-image.png?v={VER}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">

<link rel="icon" href="/favicon.ico?v=20261201k" sizes="48x48">
<link rel="icon" href="/favicon.svg?v=20261201k" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png?v=20261201k">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/plus-jakarta-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css?v={VER}">

<script type="application/ld+json">
{schema(page)}
</script>
</head>
<body>

<a href="#main-content" class="skip-link">Skip to main content</a>

<header class="site-header" id="header">
  <div class="container nav-inner">
    <a href="index.html" class="logo"><img src="assets/amrita-bd-logo.svg?v=20261201k" alt="amrita.bd" width="163" height="36"></a>
    <nav class="nav-links apps-nav" aria-label="Main">
      <a href="index.html" class="nav-link">Home</a>
      <a href="index.html#services" class="nav-link">Video Editing</a>
      <a href="index.html#portfolio" class="nav-link">Portfolio</a>
      <a href="apps.html" class="nav-link">Apps &amp; Tools</a>
    </nav>
    <div class="nav-actions">
      <a href="index.html#order-form" class="btn btn-primary btn-sm">Start a project</a>
    </div>
  </div>
</header>

<main id="main-content" tabindex="-1">

  <section class="section page-hero">
    <div class="container">
      <div class="apps-hero-inner">
        <nav class="crumbs" aria-label="Breadcrumb">
          <a href="index.html">Home</a><span aria-hidden="true">/</span><a href="{crumb_href}">{crumb_name}</a>
        </nav>
        <p class="section-eyebrow">{page["eyebrow"]}</p>
        <h1>{page["h1"]}</h1>
        <p class="apps-lead">{page["lead"]}</p>
        <div class="apps-hero-cta">
          <a href="{cta_href}"{link_attrs(cta_href)} class="btn btn-primary">{cta}</a>
          <a href="{cta2_href}"{link_attrs(cta2_href)} class="btn btn-outline">{cta2}</a>
        </div>
      </div>
    </div>
  </section>

{chr(10).join(body)}

{related(page)}

  <section class="cta-banner">
    <div class="container">
      <h2>{"Need a custom tool like this?" if page["kind"] == "app" else "Have footage or a product that needs a video?"}</h2>
      <div class="cta-actions">
        <a href="index.html#order-form" class="btn btn-primary">Get a free quote</a>
        <a href="mailto:me@amrita.bd" class="btn btn-outline-light">Email me@amrita.bd</a>
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
{footer_more()}
  <div class="container footer-bottom">
    <p>© <span id="year">2026</span> Amrita Chandra Das — video editing and custom apps &amp; tools.
      <a href="index.html">Home</a> · <a href="privacy.html">Privacy Policy</a></p>
  </div>
</footer>

<script src="js/pages.js?v={VER}"></script>
</body>
</html>
'''


if __name__ == "__main__":
    for p in PAGES:
        with open(p["file"], "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote", p["file"])
    with open("tools/footer_more.html", "w", encoding="utf-8") as f:
        f.write(footer_more() + "\n")

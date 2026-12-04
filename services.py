"""What Insta Automation AI offers to brands and business owners. Every post = one service, explained in Hinglish (Roman script),
with an illustrative example and a DM CTA. All facts here are about the SERVICE; no invented results, prices or client names."""
import json
import random

BRAND = "Insta Automation AI"
NICHES = ["Cafe", "Salon", "Clinic", "Gym", "Coaching Class", "Boutique", "Real Estate Agency", "Restaurant"]
BASE_TAGS = "#instagramautomation #socialmediamarketing #smallbusinessindia #digitalmarketing #contentcreation #instaautomationai"

S = lambda **k: k
SERVICES = [
 S(id="autopost", title="Daily Auto-Posting", icon="cal", vis="feedphone", tags="#autoposting #instagramgrowth",
   hook="Roz post karne ka **time** nahi? Hum aapka page **auto-pilot** par daal dete hain.",
   problem="Business chalate hue roz content banana aur post karna mushkil hota hai, isliye page ruk jaata hai.",
   pains=["No time to post", "Irregular posting", "Page goes quiet"],
   solve="Hum ek system set karte hain jo aapka page **roz apne aap** post karta hai.",
   gets=["Daily reels, carousels aur posters", "Fixed time par auto-posting", "Captions aur hashtags ready"],
   steps=[("Share your brief", "aap brief aur brand details dete hain"), ("We set the system", "hum content system set karte hain"), ("Page posts daily", "page roz apne aap post karta hai")],
   before="Posts only when free", after="1 planned post, every day"),
 S(id="reels", title="AI Reel Creation", icon="play", vis="reelmaker", tags="#reels #reelsmarketing #aivideo",
   hook="Reels banana **mehnat** ka kaam lagta hai? Hum unhe **AI se** banate hain.",
   problem="Editing, voiceover aur graphics mein bahut time lagta hai, aur look bhi consistent nahi rehta.",
   pains=["Editing takes hours", "No voiceover", "Inconsistent look"],
   solve="Hum voiceover, graphics, music aur subtitles ke saath **ready reels** banate hain.",
   gets=["Voiceover aur background music", "Modern graphics aur subtitles", "Instagram-ready vertical format"],
   steps=[("Pick the topic", "topic select hota hai"), ("AI builds the reel", "AI script, voice aur visuals banata hai"), ("Auto upload", "reel apne aap upload ho jaati hai")],
   before="Raw video, no edits", after="Branded reel with voice and subtitles"),
 S(id="carousel", title="Carousel & Poster Design", icon="bars", vis="slides", tags="#carouselpost #graphicdesign #branding",
   hook="Ek **carousel** mein poori baat samjhao, aur log use **save** karein.",
   problem="Plain ya random designs se brand professional nahi lagta, aur audience swipe nahi karti.",
   pains=["Random designs", "Hard to read", "No brand feel"],
   solve="Hum aapke brand colours mein **clean carousels aur posters** design karte hain.",
   gets=["Swipe-worthy carousel slides", "Posters for offers and events", "Same brand look har post mein"],
   steps=[("Share brand details", "colours aur logo humein milte hain"), ("Design set ready", "carousel aur poster template banta hai"), ("Fresh posts daily", "naye posts apne aap tayyar hote hain")],
   before="Plain text on white", after="Branded 7-slide carousel"),
 S(id="profile", title="Profile Makeover", icon="user", vis="profile", tags="#instagramprofile #instagrambio #profileoptimization",
   hook="Aapka profile **pehli nazar** mein customer ko convince karta hai?",
   problem="Adhoora bio, random highlights aur mismatch grid se naye visitors turant chale jaate hain.",
   pains=["Weak bio", "Random grid", "No highlights"],
   solve="Hum **bio, highlights aur grid** ko ek clean theme mein set karte hain.",
   gets=["Clear bio with call-to-action", "Highlights: offers, reviews, services", "Consistent grid theme"],
   steps=[("Profile audit", "hum aapka current profile check karte hain"), ("Redesign", "bio, highlights aur theme banate hain"), ("Go live", "naya profile live ho jaata hai")],
   before="Only name in the bio", after="Clear offer, city and Book Now"),
 S(id="calendar", title="30-Day Content Calendar", icon="cal", vis="calendar", tags="#contentcalendar #contentplanning #socialmediaplanning",
   hook="Kal kya post karein, ye roz **sochna** band karo.",
   problem="Bina plan ke content random ho jaata hai, aur consistency toot jaati hai.",
   pains=["Daily confusion", "Random topics", "No consistency"],
   solve="Hum **30 din ka content calendar** pehle se tayyar karte hain.",
   gets=["Month ke themes aur topics", "Reels, carousels aur posters ka mix", "Festival aur offer dates included"],
   steps=[("Understand goals", "hum aapke goals aur audience samajhte hain"), ("Plan 30 days", "30 din ke topics set karte hain"), ("You approve", "aap calendar approve karte hain")],
   before="Posting when an idea comes", after="30 days planned in advance"),
 S(id="dm", title="DM Auto-Reply & Leads", icon="chat", vis="chat", tags="#dmautomation #leadgeneration #customerservice",
   hook="Customer ka **DM** aaya aur reply late gaya? Customer **chala jaata hai**.",
   problem="Late reply milne par customer dusre brand ke paas chala jaata hai, aur enquiry kho jaati hai.",
   pains=["Slow replies", "Lost enquiries", "No lead record"],
   solve="Hum **instant replies** aur lead capture set karte hain, taaki koi enquiry miss na ho.",
   gets=["Instant reply to common questions", "Price, location aur booking links", "Lead details ek jagah saved"],
   steps=[("Common questions", "common questions ki list banti hai"), ("Auto replies", "replies aur links set hote hain"), ("Leads saved", "har lead record ho jaati hai")],
   before="Reply after one day", after="Instant reply with booking link"),
 S(id="report", title="Weekly Performance Report", icon="bars", vis="report", tags="#instagraminsights #analytics #growthreport",
   hook="Kya **kaam** kar raha hai, ye **numbers** se dekhna hai?",
   problem="Bina report ke pata nahi chalta ki kaunsa content results la raha hai.",
   pains=["No tracking", "Pure guesswork", "Wasted effort"],
   solve="Hum har hafte ek simple **report** dete hain: reach, saves aur DMs.",
   gets=["Weekly reach, saves aur DMs", "Best aur weak posts ki list", "Agle hafte ke suggestions"],
   steps=[("Track the page", "page ka data track hota hai"), ("Weekly report", "har hafte report banti hai"), ("Improve the plan", "agla plan report se behtar hota hai")],
   before="Guessing what works", after="Weekly report, clear next steps"),
 S(id="brandkit", title="Brand Kit", icon="star", vis="brandkit", tags="#brandidentity #brandkit #branding",
   hook="Har post ka look alag? Ek **brand kit** se sab **ek jaisa** dikhega.",
   problem="Alag rang aur fonts se brand yaad nahi rehta, aur page unprofessional lagta hai.",
   pains=["Different colours", "Mixed fonts", "No identity"],
   solve="Hum aapke **colours, fonts aur voice** ka ek brand kit banate hain.",
   gets=["Colour palette aur fonts", "Logo placement rules", "Brand voice for captions"],
   steps=[("Collect your assets", "aapka logo aur colours lete hain"), ("Create the kit", "brand kit tayyar hota hai"), ("Apply everywhere", "har post mein wahi look lagta hai")],
   before="A different style every post", after="One consistent brand look"),
 S(id="offers", title="Festival & Offer Campaigns", icon="bolt", vis="offers", tags="#festivaloffers #offerpost #marketingcampaign",
   hook="Festival se **pehle** offer posts ready hon, tabhi **sales** ka mauka milta hai.",
   problem="Last minute mein banaye offer posts clear nahi hote, aur ya to late ho jaate hain ya miss.",
   pains=["Last-minute rush", "Unclear offers", "Missed festivals"],
   solve="Hum festivals aur offers ke **campaigns pehle se schedule** karte hain.",
   gets=["One offer, one deadline, one action", "Festival posters aur reels", "Date se pehle scheduled"],
   steps=[("List the dates", "festival aur offer dates list hoti hain"), ("Create the posts", "posters aur reels banate hain"), ("Schedule ahead", "sab pehle se schedule ho jaata hai")],
   before="Offer posted on the day", after="Campaign scheduled a week ahead"),
 S(id="approval", title="Owner Approval Workflow", icon="check", vis="approval", tags="#brandsafety #aiautomation #workflow",
   hook="Automation ka matlab **control khona** nahi hota.",
   problem="Kai owners darte hain ki automation unke brand ki baat bigaad dega.",
   pains=["Fear of errors", "Loss of control", "Brand voice risk"],
   solve="Hum **draft, approve, post** ka workflow rakhte hain, final decision hamesha aapka.",
   gets=["Review before posting", "Edit ya reject ka option", "Brand voice safe rehti hai"],
   steps=[("System drafts", "system draft tayyar karta hai"), ("You approve", "aap approve ya edit karte hain"), ("Auto post", "approved post schedule hoti hai")],
   before="Worried about auto posts", after="Every post approved by the owner"),
 S(id="reviews", title="Reviews to Content", icon="heart", vis="reviews", tags="#socialproof #customerreviews #testimonials",
   hook="Aapke **happy customers** hi aapka sabse accha **content** hain.",
   problem="Reviews WhatsApp ya Google mein padhe rehte hain, aur Instagram par kabhi use nahi hote.",
   pains=["Reviews unused", "No social proof", "Low trust"],
   solve="Hum aapke **real reviews** ko clean posts aur stories mein badal dete hain.",
   gets=["Review posts in brand design", "Stories aur highlights ke liye cards", "Trust badhane wala social proof"],
   steps=[("Share real reviews", "aap apne real reviews bhejte hain"), ("Design them", "hum unhe posts mein badalte hain"), ("Post weekly", "posts schedule ho jaate hain")],
   before="Reviews stay in WhatsApp", after="Reviews turned into weekly posts"),
 S(id="linkedin", title="LinkedIn Page Automation", icon="user", vis="linkedin", tags="#linkedinmarketing #b2bmarketing #linkedinautomation", cta="Early access ke liye",
   hook="Instagram ke saath **LinkedIn** page bhi roz **active** rakhna hai?",
   problem="LinkedIn par B2B clients milte hain, lekin company page par posting aksar chhut jaati hai.",
   pains=["Page inactive", "No B2B content", "No time"],
   solve="Hum LinkedIn company page ke liye **posts aur document carousels** tayyar karke schedule karte hain.",
   gets=["Professional posts aur PDF carousels", "Hinglish ya English, aapki choice", "Approval ke baad hi posting"],
   steps=[("Connect your page", "page ka access safe tarike se connect hota hai"), ("B2B content plan", "B2B topics ka plan banta hai"), ("Scheduled posting", "approved posts schedule hoti hain")],
   before="LinkedIn page rarely updated", after="Two planned posts every week"),
 S(id="multi", title="Instagram + LinkedIn", icon="bolt", vis="platforms", tags="#crossplatform #contentstrategy #linkedinandinstagram", cta="Early access ke liye",
   hook="Ek hi **content**, do **platforms**: Instagram aur LinkedIn.",
   problem="Har platform ke liye alag content banana time aur paisa dono khaata hai.",
   pains=["Double work", "Different tools", "Mixed messaging"],
   solve="Hum ek content plan se **Instagram aur LinkedIn** dono ke liye posts banate hain.",
   gets=["Instagram reels aur carousels", "LinkedIn posts aur PDF carousels", "One plan, one brand voice"],
   steps=[("One content plan", "ek content plan banta hai"), ("Adapt per platform", "har platform ke format mein badalta hai"), ("Publish on both", "dono par schedule hota hai")],
   before="Two platforms, double work", after="One plan, two platforms"),
 S(id="process", title="How We Work", icon="target", vis="workflow", tags="#howitworks #automation #workflow",
   hook="Hamare saath **start** kaise karein? Sirf kuch **simple** steps.",
   problem="Naye system ka naam sunke lagta hai ki setup bahut complicated hoga.",
   pains=["Setup fear", "Tech confusion", "Long process"],
   solve="Hum poora setup sambhalte hain, aap sirf brief dete hain aur approve karte hain.",
   gets=["Free discussion aur brief", "Brand kit aur content plan", "Auto-posting aur weekly report"],
   steps=[("Discuss", "pehle hum aapka business samajhte hain"), ("Setup", "brand kit aur plan banate hain"), ("Go live", "posting shuru ho jaati hai")],
   before="Not sure where to start", after="Live in a few simple steps"),
 S(id="who", title="Who We Help", icon="eye", vis="who", tags="#localbusiness #smallbusinesses #businessowners",
   hook="Ye service **kiske** liye hai? Har **local brand** ke liye.",
   problem="Chhote businesses ke paas marketing team nahi hoti, lekin competition badhta ja raha hai.",
   pains=["No marketing team", "Small budget", "Rising competition"],
   solve="Cafes, salons, clinics, gyms aur coaching classes jaise businesses ke liye hum **ready system** dete hain.",
   gets=["Niche-wise content ideas", "Local audience par focus", "Budget-friendly setup"],
   steps=[("Tell us your niche", "aap apna niche aur audience batate hain"), ("We tailor it", "hum content aapke niche ke hisaab se banate hain"), ("Grow steadily", "page steady chalta rehta hai")],
   before="No time, no team", after="A ready content system"),
]
BY_ID = {s["id"]: s for s in SERVICES}


def plain(s):
    return s.replace("**", "")


def video(svc, niche):
    """-> dict with scenes (say + vis data), caption, tags  (reel)"""
    sv = svc
    st = sv["steps"]
    cta_pre = sv.get("cta", "Apne brand ke liye ye setup chahiye?")
    cta = f"{cta_pre} **{BRAND}** ko DM karein, aur **AUTOMATE** likhein." if "cta" not in sv else f"{cta_pre} **{BRAND}** ko DM karein, aur **EARLY** likhein."
    sc = [
        {"vis": "hero", "say": sv["hook"]},
        {"vis": "problem", "say": sv["problem"]},
        {"vis": sv["vis"], "say": sv["solve"]},
        {"vis": "gets", "say": "Aapko milta hai: " + ", ".join(sv["gets"][:2]) + ", aur " + sv["gets"][2] + "."},
        {"vis": "steps", "say": f"Process simple hai. Pehle {st[0][1]}, phir {st[1][1]}, aur last mein {st[2][1]}."},
        {"vis": "example", "say": f"Ek {niche} ka illustrative example. Pehle: {sv['before']}. Ab: {sv['after']}."},
        {"vis": "brand", "say": cta},
    ]
    for s in sc:
        s["svc"] = sv
        s["niche"] = niche
    return {"id": f"{sv['id']}_{niche.replace(' ', '').lower()}", "title": sv["title"], "tag": sv["title"].upper(), "scenes": sc, "caption": caption(sv, niche), "tags": hashtags(sv)}


def hashtags(sv):
    return sv["tags"] + " " + BASE_TAGS


def caption(sv, niche):
    early = sv.get("cta")
    ask = f"Early access ke liye {BRAND} ko DM karein: EARLY" if early else f"Apne brand ke liye ye setup chahiye? {BRAND} ko DM karein: AUTOMATE"
    return (f"{plain(sv['hook'])}\n\n{plain(sv['solve'])}\n\n" + "\n".join("✅ " + g for g in sv["gets"]) +
            f"\n\n(Example: {niche}, sirf illustration hai.)\n\n{ask}")


def pick(state, rng=random):
    """next service: every service once (shuffled) before any repeats; niche rotates"""
    q = state.setdefault("queue", [])
    if not q:
        q.extend(rng.sample([s["id"] for s in SERVICES], len(SERVICES)))
    sid = q.pop(0)
    n = state["niche_i"] = state.get("niche_i", 0) + 1
    return BY_ID[sid], NICHES[n % len(NICHES)]

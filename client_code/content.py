"""The words of the quiet reading pages (Pages.Reading): similar but different, for someone I care about, affordable
care in Québec, and the official pages behind each manual entry. French lives in content_fr.py.

Every fact here comes from the page named in its `sources`, opened on CHECKED. When you change a sentence, open the
source again; a professional's review of the page disappears by itself, because the page's text changed (bm.version).

A page = {title, lead, folds: [{h, ps, ul, links, open}], sources: [[name, url]]}; a pair also has a, b and rows.
"""

CHECKED = "2026-12-26"

NIMH = "https://www.nimh.nih.gov/health/"
NHS = "https://www.nhs.uk/"
NHSM = "https://www.nhs.uk/mental-health/conditions/"
FEEL = "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/"

# Manual entry id -> the official pages about the same thing. Entries without one say so ("no official page").
SOURCES = {
    "adhd": [["NIMH", NIMH + "topics/attention-deficit-hyperactivity-disorder-adhd"], ["NHS", NHS + "conditions/adhd-adults/"]],
    "gad": [["NIMH", NIMH + "publications/generalized-anxiety-disorder-gad"], ["NHS", NHSM + "generalised-anxiety-disorder-gad/"]],
    "panic": [["NIMH", NIMH + "publications/panic-disorder-when-fear-overwhelms"], ["NHS", NHSM + "panic-disorder/"]],
    "social": [["NIMH", NIMH + "publications/social-anxiety-disorder-more-than-just-shyness"], ["NHS", NHSM + "social-anxiety/"]],
    "phobia": [["NHS", NHSM + "phobias/overview/"]],
    "health": [["NHS", NHSM + "health-anxiety/"]],
    "ocd": [["NIMH", NIMH + "topics/obsessive-compulsive-disorder-ocd"], ["NHS", NHSM + "obsessive-compulsive-disorder-ocd/overview/"]],
    "ptsd": [["NIMH", NIMH + "topics/post-traumatic-stress-disorder-ptsd"], ["NHS", NHSM + "ptsd-post-traumatic-stress-disorder/"]],
    "cptsd": [["US National Center for PTSD", "https://www.ptsd.va.gov/professional/treat/essentials/complex_ptsd.asp"], ["NHS", NHSM + "ptsd-post-traumatic-stress-disorder/"]],
    "suicidal": [["NIMH", NIMH + "topics/suicide-prevention"], ["NHS", FEEL + "behaviours/help-for-suicidal-thoughts/"]],
    "depression": [["NIMH", NIMH + "topics/depression"], ["WHO", "https://www.who.int/news-room/fact-sheets/detail/depression"]],
    "pdd": [["NIMH", NIMH + "statistics/persistent-depressive-disorder-dysthymic-disorder"]],
    "bipolar": [["NIMH", NIMH + "topics/bipolar-disorder"], ["NHS", NHSM + "bipolar-disorder/"]],
    "seasonal": [["NIMH", NIMH + "publications/seasonal-affective-disorder"], ["NHS", NHSM + "seasonal-affective-disorder-sad/overview/"]],
    "burnout": [["WHO", "https://www.who.int/news/item/28-05-2019-burn-out-an-occupational-phenomenon-international-classification-of-diseases"], ["NHS, stress", FEEL + "feelings-and-symptoms/stress/"]],
    "grief": [["American Psychiatric Association", "https://www.psychiatry.org/patients-families/prolonged-grief-disorder"], ["NHS", FEEL + "feelings-and-symptoms/grief-bereavement-loss/"]],
    "adjustment": [["MedlinePlus", "https://medlineplus.gov/ency/article/000932.htm"]],
    "perinatal": [["NIMH", NIMH + "publications/perinatal-depression"], ["NHS", NHSM + "post-natal-depression/overview/"]],
    "pmdd": [["US Office on Women’s Health", "https://womenshealth.gov/menstrual-cycle/premenstrual-syndrome/premenstrual-dysphoric-disorder-pmdd"], ["NHS", NHS + "conditions/pre-menstrual-syndrome/"]],
    "autism": [["NIMH", NIMH + "topics/autism-spectrum-disorders-asd"], ["NHS", NHS + "conditions/autism/what-is-autism/"]],
    "insomnia": [["NHLBI", "https://www.nhlbi.nih.gov/health/insomnia"], ["NHS", NHS + "conditions/insomnia/"]],
    "bedtime": [["NHS, sleep", NHS + "live-well/sleep-and-tiredness/how-to-get-to-sleep/"]],
    "binge": [["NHS", NHSM + "binge-eating/overview/"], ["NIMH", NIMH + "topics/eating-disorders"]],
    "bulimia": [["NHS", NHSM + "bulimia/overview/"], ["NIMH", NIMH + "topics/eating-disorders"]],
    "anorexia": [["NHS", NHSM + "anorexia/overview/"], ["NIMH", NIMH + "topics/eating-disorders"]],
    "bdd": [["NHS", NHSM + "body-dysmorphia/"]],
    "alcohol": [["NIAAA", "https://www.niaaa.nih.gov/publications/brochures-and-fact-sheets/understanding-alcohol-use-disorder"], ["NHS", NHS + "conditions/alcohol-use-disorder/"]],
    "substances": [["NIMH", NIMH + "topics/substance-use-and-mental-health"]],
    "gambling": [["NHS", NHS + "live-well/addiction-support/gambling-addiction/"]],
    "gaming": [["WHO", "https://www.who.int/standards/classifications/frequently-asked-questions/gaming-disorder"]],
    "csbd": [["World Psychiatry, on the ICD-11 diagnosis", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5775124/"]],
    "bfrb": [["NHS, skin picking", NHSM + "skin-picking-disorder/"], ["NHS, hair pulling", NHSM + "trichotillomania/"]],
    "npd": [["American Psychiatric Association", "https://www.psychiatry.org/patients-families/personality-disorders/what-are-personality-disorders"], ["NHS", NHSM + "personality-disorder/"]],
    "bpd": [["NIMH", NIMH + "topics/borderline-personality-disorder"], ["NHS", NHSM + "borderline-personality-disorder/overview/"]],
    "avoidant": [["MedlinePlus", "https://medlineplus.gov/ency/article/000940.htm"]],
    "ocpd": [["MedlinePlus", "https://medlineplus.gov/ency/article/000942.htm"]],
    "abuse": [["NHS", NHS + "live-well/getting-help-for-domestic-violence/"]],
    "loneliness": [["NHS", FEEL + "feelings-and-symptoms/feeling-lonely/"]],
    "selfesteem": [["NHS", NHS + "mental-health/self-help/tips-and-support/raise-low-self-esteem/"]],
    "perfectionism": [["Centre for Clinical Interventions, Western Australia", "https://www.cci.health.wa.gov.au/Resources/Looking-After-Yourself/Perfectionism"]],
    "pleasing": [["Centre for Clinical Interventions, on assertiveness", "https://www.cci.health.wa.gov.au/Resources/Looking-After-Yourself/Assertiveness"]],
    "anger": [["NHS", FEEL + "feelings-and-symptoms/anger/"]],
    "dpdr": [["NHS", NHSM + "dissociative-disorders/"]],
    "psychosis": [["NIMH", NIMH + "publications/understanding-psychosis"], ["NHS", NHSM + "psychosis/overview/"]],
    "selfharm": [["NHS", FEEL + "behaviours/self-harm/why-people-self-harm/"]],
    "cen": [["WHO, child maltreatment", "https://www.who.int/news-room/fact-sheets/detail/child-maltreatment"]],
    "acoa": [["American Academy of Child and Adolescent Psychiatry", "https://www.aacap.org/AACAP/Families_and_Youth/Facts_for_Families/FFF-Guide/Children-Of-Alcoholics-017.aspx"]],
}


def _src(*ids):
    out = []
    for i in ids:
        for s in SOURCES[i]:
            if s[1] not in [x[1] for x in out]:
                out.append(s)
    return out


CAN_TELL = "A professional can tell."

# ---------------------------------------------------------------- similar but different
# rows = [question, how it is for a, how it is for b]; tell = why it is worth asking, and it always ends with CAN_TELL.
MIXUPS = {
    "adhd-anxiety": {
        "title": "ADHD or anxiety?", "lead": "Both can leave you restless and unable to concentrate.", "a": "ADHD", "b": "Anxiety", "ids": ["adhd", "gad"],
        "rows": [
            ["What takes your attention", "Almost anything. It drifts, also when you are calm.", "Mostly worry. It is hard to think past it."],
            ["When it began", "In childhood, even if nobody named it.", "At any age."],
            ["How it runs", "Steady over the years, in more than one part of life.", "More worry on most days for months; it can ease and come back."]],
        "tell": "Some people have both, and treatment differs. " + CAN_TELL, "sources": _src("adhd", "gad")},
    "depression-burnout": {
        "title": "Depression or burnout?", "lead": "Both can feel like an empty tank.", "a": "Depression", "b": "Burnout", "ids": ["depression", "burnout"],
        "rows": [
            ["Where it shows", "In every part of life, also on days off.", "The word is only about work: stress there that has not been managed."],
            ["What it feels like", "Low mood or no interest, most of the day, nearly every day, for two weeks or more.", "Exhaustion, distance or cynicism about the job, and feeling less able to do it."],
            ["What it is", "A diagnosis.", "Not a medical condition. WHO calls it an occupational phenomenon."]],
        "tell": "If rest does not help, or it follows you home, ask. " + CAN_TELL, "sources": _src("depression", "burnout")},
    "depression-bipolar": {
        "title": "Depression or bipolar disorder?", "lead": "The low periods can look the same.", "a": "Depression", "b": "Bipolar disorder", "ids": ["depression", "bipolar"],
        "rows": [
            ["The ups", "None, apart from ordinary good days.", "Periods of being unusually up, wired or irritable, with much more energy."],
            ["Sleep during the ups", "No such periods.", "Often far less sleep without feeling tired."],
            ["Medicine", "Antidepressants are one common option.", "Different medicines are used. Tell your doctor about any high periods before starting one."]],
        "tell": "Many people only ask for help when they are low, so mention the ups too. " + CAN_TELL, "sources": _src("depression", "bipolar")},
    "grief-depression": {
        "title": "Grief or depression?", "lead": "Sadness, poor sleep and no appetite belong to both.", "a": "Grief", "b": "Depression", "ids": ["grief", "depression"],
        "rows": [
            ["What it is about", "The person you lost. It often comes in waves.", "Everything, and often yourself."],
            ["Good moments", "They can sit beside the sadness.", "It is hard to feel pleasure in anything."],
            ["Over time", "For most people it slowly becomes less intense. For some it stays strong for a year or more, and there is help for that.", "It lasts two weeks or more and does not simply pass."]],
        "tell": "Loss can also bring on depression, and both deserve company. " + CAN_TELL, "sources": _src("grief", "depression")},
    "panic-anxiety": {
        "title": "Panic attack or anxiety?", "lead": "One is a wave, the other is a tide.", "a": "Panic attack", "b": "Anxiety", "ids": ["panic", "gad"],
        "rows": [
            ["How it starts", "Suddenly, sometimes for no clear reason, even in sleep.", "Slowly, around things you worry about."],
            ["How long", "Often 5 to 20 minutes, sometimes up to an hour.", "Hours, days or longer, in the background."],
            ["In the body", "Racing heart, shaking, short of breath, a fear of dying.", "Tense muscles, tiredness, poor sleep, feeling on edge."]],
        "tell": "Chest pain that is new, or that does not pass, needs emergency care: do not guess. For the rest, " + CAN_TELL[0].lower() + CAN_TELL[1:], "sources": _src("panic", "gad")},
    "ocd-perfectionism": {
        "title": "OCD or perfectionism?", "lead": "Both can mean checking, order and “just one more time”.", "a": "OCD", "b": "Perfectionism", "ids": ["ocd", "perfectionism"],
        "rows": [
            ["The thoughts", "Unwanted thoughts that keep coming back and upset you.", "Very high standards that you mostly agree with."],
            ["The actions", "Done to quieten the fear, even when they make no sense to you.", "Done to get it right."],
            ["What it is", "A diagnosis, with treatment that works for many people.", "A trait, not a diagnosis. It can still wear you out."]],
        "tell": "People with OCD often wait years because they feel ashamed of the thoughts. Clinicians have heard them before. " + CAN_TELL, "sources": _src("ocd", "perfectionism")},
    "ptsd-cptsd": {
        "title": "PTSD or complex PTSD?", "lead": "Both can follow something terrible. Neither means you are weak.", "a": "PTSD", "b": "Complex PTSD", "ids": ["ptsd", "cptsd"],
        "rows": [
            ["What they share", "Reliving it, avoiding reminders, feeling always on guard.", "The same three."],
            ["What is added", "No more is needed.", "Strong trouble with emotions, a very low view of yourself, and trouble feeling close to people."],
            ["In the manuals", "A diagnosis in both the DSM and the ICD.", "A diagnosis in the WHO’s ICD-11. The DSM counts it as part of PTSD."]],
        "tell": "Trauma treatment exists for both. " + CAN_TELL, "sources": _src("ptsd", "cptsd")},
    "autism-socialanxiety": {
        "title": "Autism or social anxiety?", "lead": "Both can make people tiring.", "a": "Autism", "b": "Social anxiety", "ids": ["autism", "social"],
        "rows": [
            ["What is hard", "Reading unspoken rules, or the noise and light around people.", "The fear of being judged or embarrassed."],
            ["Alone or with safe people", "Routines, deep interests and sensory needs are still there.", "Much of it fades."],
            ["When it began", "From early childhood, though many people are only recognised as adults.", "Often in childhood or the teens."]],
        "tell": "Many autistic people are anxious too, so it can be both. " + CAN_TELL, "sources": _src("autism", "social")},
    "bpd-bipolar": {
        "title": "Borderline or bipolar?", "lead": "Both involve strong moods, and the names sound alike.", "a": "Borderline personality disorder", "b": "Bipolar disorder", "ids": ["bpd", "bipolar"],
        "rows": [
            ["How moods move", "Quickly, often in answer to something between people.", "In longer episodes, days to weeks or more."],
            ["Between moods", "A lasting fear of being left, and an unsteady sense of who you are.", "Often a return to your usual self."],
            ["What helps", "Talking therapies made for it.", "Medicine, usually together with talking therapy."]],
        "tell": "Both can bring thoughts of self-harm, and both can get better. " + CAN_TELL, "sources": _src("bpd", "bipolar")},
}

# Manual entry -> its pair pages ("Often mixed up with" links there first)
PAIRS_OF = {}
for _k, _m in MIXUPS.items():
    for _i in _m["ids"]:
        PAIRS_OF.setdefault(_i, []).append(_k)

# ---------------------------------------------------------------- for someone I care about
_HELP_SRC = [["NHS, helping someone with depression", NHS + "mental-health/advice-for-life-situations-and-events/how-to-help-someone-with-depression/"],
             ["CAMH, suicide prevention", "https://www.camh.ca/en/health-info/mental-illness-and-addiction-index/suicide"],
             ["#BeThe1To, five steps", "https://www.bethe1to.com/bethe1to-steps-evidence/"],
             ["Samaritans, supporting someone", "https://www.samaritans.org/how-we-can-help/if-youre-worried-about-someone-else/how-support-someone-youre-worried-about/"]]
_DANGER = {"h": "If you think they are in danger", "ps": [
    "Ask directly: “Are you thinking about suicide?” Asking does not put the idea in someone’s head.",
    "Listen, take the answer seriously and stay with them. Move anything they could use to hurt themselves out of reach, if you can do that safely.",
    "Call a crisis line together. If they have tried, or are about to, call your emergency number and do not leave them alone unless you are at risk."], "help": True}
_YOU = {"h": "Looking after yourself", "ul": [
    "You can support someone without being their only support.",
    "Keep your own sleep, meals and people.",
    "Decide what you can offer, and promise only that.",
    "Crisis lines and family associations are for you too."],
    "links": [["CAP santé mentale, for families in Québec: 1 844 POUR MOI", "https://www.capsantementale.ca/"]]}
CARE = {
    "partner": {
        "title": "For your partner", "lead": "You do not have to fix it. Being on the same side already helps.",
        "folds": [
            {"h": "What helps", "open": True, "ul": ["Say what you see, without a label: “You’ve been quiet and up at night. I’m worried about you.”",
                "Ask what would help today, and offer one thing you can really do.", "Offer to sit beside them while they book the appointment.", "Keep the small ordinary things you do together."]},
            {"h": "What to avoid saying", "ul": ["“Just think positive.”", "“Other people have it worse.”", "“You’re doing this to me.”", "Any diagnosis, above all in an argument."]},
            _YOU, _DANGER,
            {"h": "If you are the one who is afraid", "ps": ["Illness is not a reason to accept threats, control or violence. If you change what you do because you fear their reaction, talk to an abuse line. It is open to people who are not sure."], "help": True}],
        "sources": _HELP_SRC},
    "parent": {
        "title": "For your child or teenager", "lead": "Feeling listened to can make a huge difference, even when they say little.",
        "folds": [
            {"h": "What helps", "open": True, "ul": ["Pick a side-by-side moment: the car, a walk, the dishes.", "Listen more than you talk, and thank them for telling you.",
                "Ask the people who see them often, such as a teacher, what they notice.", "Look for help if it lasts for weeks, upsets them or you, or gets in the way of school, home or friends."]},
            {"h": "What to avoid saying", "ul": ["“It’s just a phase.”", "“What have you got to be sad about?”", "“You’re only doing it for attention.”", "“Promise me you’ll stop.”"]},
            {"h": "Lines for young people", "ps": ["Young people can call or text without you. In Canada, Kids Help Phone answers day and night: 1-800-668-6868, or text CONNECT to 686868. For other countries, press Help now."], "help": True},
            _YOU, _DANGER],
        "sources": [["NIMH, children and mental health", NIMH + "publications/children-and-mental-health"], ["YoungMinds, for parents", "https://www.youngminds.org.uk/parent/"]] + _HELP_SRC[1:3]},
    "friend": {
        "title": "For your friend", "lead": "A short message is better than a perfect one.",
        "folds": [
            {"h": "What helps", "open": True, "ul": ["“No need to answer. I’m thinking of you.”", "Suggest something small with a time: “Walk on Thursday at six?”",
                "Keep inviting them, also after a no.", "Ask if they have someone professional to talk to, and offer to help find one."]},
            {"h": "What to avoid saying", "ul": ["“Cheer up.”", "“Let me know if you need anything.” It gives them a job.", "“I know exactly how you feel.”", "Their story, to anyone else, unless they are in danger."]},
            _YOU, _DANGER],
        "sources": _HELP_SRC},
}

# ---------------------------------------------------------------- affordable care in Québec
AFFORDABLE = {
    "title": "Affordable care in Québec", "lead": "Start with one call: 811, option 2, Info-Social. It is free, day and night, and they can point you to the rest.",
    "folds": [
        {"h": "Free: Info-Social 811", "open": True, "ps": ["Dial 811 and choose option 2 to talk to a psychosocial worker, for yourself or for someone close to you. Free and confidential, every hour of the year."],
         "links": [["Info-Social 811", "https://www.quebec.ca/en/health/finding-a-resource/info-social-811"]]},
        {"h": "Free: your CLSC or family doctor", "ps": ["Public health and social services institutions in Québec offer mental health care free of charge. You can ask at a CLSC, at your family medicine group, or where you study.",
            "Someone looks at your situation and needs, and suggests what fits. That can be guided self-care, a group, meetings with a worker, or psychotherapy. This programme is called PQPTM, “from self-care to psychotherapy”."],
         "links": [["Find a CLSC (in French)", "https://sante.gouv.qc.ca/en/repertoire-ressources/clsc/"], ["How stepped care works", "https://www.quebec.ca/en/health/mental-health/finding-help-and-support-for-mental-health/stepped-mental-health-care-services"]]},
        {"h": "No family doctor? The GAP", "ps": ["The Primary Care Access Point finds you a health service if you have no family doctor. Fill in the form online, or call 811, option 3. The phone line is open from 8 to 8 on weekdays and from 8 to 4 on weekends and holidays."],
         "links": [["GAP, on quebec.ca", "https://www.quebec.ca/en/health/finding-a-resource/primary-care-access-point"]]},
        {"h": "Lower cost: university clinics", "ps": ["Supervised trainees see people at reduced fees. At the Université de Montréal clinic a 50-minute meeting costs $55, and a full neuropsychological assessment $800 (rates from August 2026).",
            "McGill has a clinic too. Ask it for its fees and waiting time."],
         "links": [["Université de Montréal clinic (in French)", "https://psy.umontreal.ca/ressources-services/clinique-universitaire-de-psychologie/"], ["McGill clinic", "https://www.mcgill.ca/edu-ecp/about/clinic"]]},
        {"h": "Private: a psychologist or psychotherapist", "ps": ["A 50-minute session usually costs $120 to $180, says the Ordre des psychologues du Québec. Most group insurance pays at least a part, so check yours first."],
         "links": [["What it costs, by the Ordre", "https://www.ordrepsy.qc.ca/english/how-much-does-it-cost"]]},
        {"h": "Who does what", "ul": [
            "Family doctor: rules out physical causes, can diagnose, prescribe and refer.",
            "Psychologist: assesses, can diagnose mental disorders, gives psychotherapy. Does not prescribe.",
            "Psychiatrist: a medical doctor who can diagnose and prescribe. You usually need a referral.",
            "Psychotherapist: in Québec only psychologists, doctors and people with a permit from the Ordre may practise psychotherapy.",
            "Social worker: helps with what is happening around you, at the CLSC or through 811."],
         "links": [["Who may practise psychotherapy", "https://www.ordrepsy.qc.ca/english/who-practices-psychotherapy"]]},
        {"h": "Community help", "ps": ["211 lists community organisations near you. In Greater Montréal it is free, in many languages, day and night."], "links": [["211 Grand Montréal", "https://www.211qc.ca/en/"]]}],
    "sources": [["Gouvernement du Québec", "https://www.quebec.ca/en/health/mental-health/finding-help-and-support-for-mental-health/stepped-mental-health-care-services"],
                ["Ordre des psychologues du Québec", "https://www.ordrepsy.qc.ca/english/how-much-does-it-cost"], ["Université de Montréal", "https://psy.umontreal.ca/ressources-services/clinique-universitaire-de-psychologie/"]]}

# ---------------------------------------------------------------- get care (#help): who does what, therapies, by country, the appointment
HELP = {
    "title": "Get care", "lead": "Start with a family doctor, or with one phone call. You don’t have to know what it is first.",
    "folds": [
        {"h": "Who does what", "ul": [
            "Family doctor (GP): Rules out physical causes (thyroid, anaemia, vitamin levels, sleep apnoea, medication side effects), can prescribe common medications and refer you on. Often the fastest door in.",
            "Clinical psychologist: Assesses and treats with talk therapy. Can diagnose in most places; usually can’t prescribe. Good for ADHD and autism assessments, anxiety, depression, trauma.",
            "Psychiatrist: A medical doctor specialised in mental health: diagnosis and medication, especially for bipolar disorder, psychosis, severe depression or complex cases.",
            "Therapist, counsellor, social worker: Psychotherapists, licensed counsellors (LPC/LMHC), clinical social workers (LCSW) and others. Titles are regulated differently by country: check registration.",
            "Neuropsychologist: Detailed testing of attention, memory and learning. Useful for complicated ADHD, autism or learning questions.",
            "Psychiatric nurse practitioner: In some countries, can assess, diagnose and prescribe. Often shorter waits than psychiatrists.",
            "Peer support worker: Someone trained who has been through it themselves. Groups like AA, SMART Recovery, CoDA or ACA are peer-led too.",
            "Coach: Can help with goals and habits (ADHD coaching is popular) but isn’t a regulated health profession and can’t diagnose or treat.",
        ]},
        {"h": "Which therapy for what", "ul": [
            "CBT: Cognitive behavioural therapy: change unhelpful thinking and behaviour patterns, with homework. Best evidence for: Depression, anxiety, panic, social anxiety, OCD (as ERP), insomnia (as CBT-I), eating disorders (CBT-E).",
            "Behavioural activation: Re-engage with activities that bring pleasure and meaning. Best evidence for: Depression.",
            "ERP: Exposure and response prevention: face the fear, skip the ritual. Best evidence for: OCD, health anxiety, BDD.",
            "DBT: Dialectical behaviour therapy: skills for emotions, distress, relationships and mindfulness. Best evidence for: BPD, self-harm, intense emotions.",
            "ACT: Acceptance and commitment therapy: unhook from thoughts, act on values. Best evidence for: Anxiety, chronic pain, depression, stress.",
            "CPT, PE, EMDR: Trauma-focused therapies that process memories so they lose their charge. Best evidence for: PTSD and complex PTSD.",
            "IPT: Interpersonal therapy: work on relationships, roles and grief. Best evidence for: Depression, postpartum depression.",
            "Schema therapy: Change deep patterns (“schemas”) formed in childhood, including reparenting. Best evidence for: Personality disorders, chronic problems, childhood wounds.",
            "Psychodynamic: Explore how past experiences and unconscious patterns shape the present. Best evidence for: Depression, relationship patterns, personality.",
            "MBCT: Mindfulness-based cognitive therapy, usually in groups. Best evidence for: Preventing depression relapse.",
            "EFT / Gottman: Couples therapies built on attachment and decades of relationship research. Best evidence for: Couples conflict, attachment problems.",
            "CBT-I: CBT for insomnia: sleep window, stimulus control, worry tools. Best evidence for: Chronic insomnia (first-line before pills).",
            "Family-based treatment: Parents take charge of meals with a therapist’s support. Best evidence for: Anorexia in teenagers.",
        ]},
        {"h": "Finding it in your country", "ul": [
            "United States: Your primary care doctor, your insurer’s directory or an Employee Assistance Program (often a few free sessions). Low-cost: community mental health centres, university training clinics, Open Path Collective (sliding scale). Search directories like Psychology Today by issue and insurance. 988 for crisis.",
            "Canada: Your family doctor or a walk-in clinic. Québec: your local CLSC, or Info-Social 811 (option 2) to talk to a social worker now. Many workplace plans cover psychologists; employers’ EAPs offer free sessions. 988 for crisis.",
            "United Kingdom: Your GP, or self-refer to NHS Talking Therapies in England (free CBT and counselling; no GP needed). Scotland, Wales and Northern Ireland have their own routes through your GP. Samaritans 116 123 for crisis.",
            "Ireland: Your GP, or HSE counselling services; 116 123 (Samaritans) and text 50808 for crisis.",
            "Australia: A GP can make a Mental Health Treatment Plan for Medicare-subsidised psychology sessions. Head to Health for options. Lifeline 13 11 14.",
            "Everywhere else: Start with a doctor or a local health line. findahelpline.com lists free helplines in more than 175 countries.",
        ], "links": [["Affordable care in Québec", "#affordable"]]},
        {"h": "Questions to ask a therapist", "ul": [
            "What’s your experience with people with my kind of problem?",
            "Which approach do you use, and what’s the evidence for it?",
            "How will we know if it’s working, and when should we review?",
            "How long does treatment usually take?",
            "What does it cost, and do you offer a sliding scale?",
            "What happens between sessions?",
        ]},
        {"h": "When to look for someone else", "ul": [
            "They promise a cure, or a fixed number of sessions for anything",
            "They push one method for every problem",
            "They talk about themselves more than about you",
            "They dismiss your questions, culture or identity",
            "They blur boundaries (friendship, money, touch)",
            "You feel worse after months with no plan to change course",
        ], "ps": ["It’s fine to switch. Many people try more than one before it clicks."]}],
    "sources": [["NIMH, getting help", "https://www.nimh.nih.gov/health/find-help"], ["NHS, mental health services", "https://www.nhs.uk/nhs-services/mental-health-services/"], ["Gouvernement du Québec", "https://www.quebec.ca/en/health/mental-health/finding-help-and-support-for-mental-health/stepped-mental-health-care-services"]]}

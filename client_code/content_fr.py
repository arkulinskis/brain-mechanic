"""Le manuel en français du Québec (#fr). What is translated: the start page, the help lines (theme/assets/bm-help.js),
the safety page, seven manual entries, and the two screeners whose official Canadian French version is free to use
(PHQ-9 and GAD-7, phqscreeners.com). Everything else is English, and #fr says so.

The translation has not been read by a French-speaking professional: NOTE says that on every page, and trust.py shows a
reviewer's name only when an admin enters one. Typography: Québec rules (space before a colon, none before ? ! ;).
"""

NOTE = "Traduit de l’anglais, pas encore révisé par une personne professionnelle francophone."

_Q = "https://www.quebec.ca/"
MANUAL = {
    "depression": {
        "title": "Dépression",
        "lead": "Le moteur tourne encore, mais il n’y a plus de puissance, et le tableau de bord dit que tout est de votre faute.",
        "signs": ["Une humeur basse ou vide, ou presque plus d’intérêt pour rien", "Dormir beaucoup plus ou beaucoup moins",
                  "Une grande fatigue; même se doucher demande un effort", "De la culpabilité, des mots très durs envers soi"],
        "next": ["Répondre au PHQ-9 (9 questions)", "#fr/scan/phq9"],
        "folds": [
            {"h": "Quand consulter", "open": True, "ul": ["Ces signes durent depuis deux semaines ou plus", "Le travail, les études ou les soins de base deviennent difficiles",
                "Vous pensez au suicide : parlez à quelqu’un aujourd’hui"], "help": True, "help_text": "Aide maintenant"},
            {"h": "Ce que vous pouvez essayer", "ul": ["Agir d’abord, l’envie vient après : prévoir une petite activité faisable.", "Voir la lumière du jour et bouger un peu, même dix minutes.",
                "Se lever à la même heure.", "Écrire à une personne, même un simple texto.", "Remarquer la « voix de la dépression » sans la prendre pour un fait."]},
            {"h": "Ce que font les professionnels", "ps": ["Les thérapies par la parole et les antidépresseurs aident. Pour une dépression modérée ou grave, les deux ensemble fonctionnent souvent mieux.",
                "Un médecin vérifie aussi la thyroïde, l’anémie et les médicaments que vous prenez."]},
            {"h": "Sous le capot", "ps": ["La dépression est plus que de la tristesse. Elle change le sommeil, l’énergie, la pensée et la motivation. Annuler ses plans et rester au lit ressemble à du repos, mais coupe aussi ce qui remonte l’humeur.",
                "Un diagnostic demande cinq signes sur neuf pendant au moins deux semaines, et une personne qualifiée pour le poser."]}],
        "sources": [["Gouvernement du Québec", _Q + "sante/sante-mentale/s-informer-sur-sante-mentale-et-troubles-mentaux/mieux-comprendre-troubles-mentaux/depression"],
                    ["OMS", "https://www.who.int/fr/news-room/fact-sheets/detail/depression"]]},
    "gad": {
        "title": "Anxiété généralisée",
        "lead": "Un détecteur de fumée qui sonne pour une rôtie, la météo, les courriels et la santé de tout le monde, toute la journée.",
        "signs": ["Une inquiétude qui saute d’un sujet à l’autre", "L’impression qu’il faut s’inquiéter pour être prêt", "Muscles tendus, maux de tête, ventre serré", "Un sommeil difficile parce que la tête continue"],
        "next": ["Répondre au GAD-7 (7 questions)", "#fr/scan/gad7"],
        "folds": [
            {"h": "Quand consulter", "open": True, "ul": ["L’inquiétude remplit presque toutes vos journées depuis des mois", "Vous évitez des choses, ou vous n’arrivez plus à travailler", "Vous prenez de l’alcool ou des médicaments pour l’éteindre"]},
            {"h": "Ce que vous pouvez essayer", "ul": ["Donner un rendez-vous à l’inquiétude : 15 minutes par jour, à la même heure, par écrit.", "Se demander : « Est-ce que je peux agir là-dessus aujourd’hui? » Si oui, agir. Sinon, laisser passer.",
                "Couper la caféine deux semaines et observer.", "Bouger : l’exercice aide vraiment."]},
            {"h": "Ce que font les professionnels", "ps": ["La thérapie cognitivo-comportementale (TCC) est le premier choix. Des médicaments aident aussi beaucoup de gens. Un médecin peut d’abord vérifier la thyroïde, la caféine et d’autres causes physiques."]},
            {"h": "Sous le capot", "ps": ["Le système d’alarme du cerveau surestime le danger et sous-estime votre capacité d’y faire face. Quand rien de grave n’arrive, c’est l’inquiétude qui reçoit le mérite.",
                "Un diagnostic demande une inquiétude excessive et difficile à contrôler, presque tous les jours, pendant au moins six mois."]}],
        "sources": [["Gouvernement du Québec", _Q + "sante/sante-mentale/s-informer-sur-sante-mentale-et-troubles-mentaux/mieux-comprendre-troubles-mentaux/anxiete-generalisee"], ["NIMH (en anglais)", "https://www.nimh.nih.gov/health/publications/generalized-anxiety-disorder-gad"]]},
    "panic": {
        "title": "Attaques de panique",
        "lead": "L’alarme d’incendie hurle sans feu, puis on commence à avoir peur de l’alarme elle-même.",
        "signs": ["Une vague de terreur qui monte en quelques minutes", "Cœur qui bat fort, souffle court, étourdissements, picotements", "La peur de mourir ou de perdre le contrôle", "Éviter les endroits où c’est déjà arrivé"],
        "next": ["Respirer lentement (en anglais)", "#toolbox/breath_slow"],
        "folds": [
            {"h": "Quand consulter", "open": True, "ul": ["Une douleur à la poitrine qui n’a jamais été vérifiée par un médecin", "Vous évitez les magasins, les transports ou de sortir de chez vous", "Les attaques reviennent plusieurs fois par semaine"]},
            {"h": "Ce que vous pouvez essayer", "ul": ["Laisser passer la vague au lieu de la combattre : « C’est de la panique. Ça monte et ça passe. »", "Allonger l’expiration : inspirer sur 4, expirer sur 6 à 8.", "Rester où vous êtes jusqu’à ce que ça baisse, si l’endroit est sûr."]},
            {"h": "Ce que font les professionnels", "ps": ["La TCC de la panique a de très bonnes preuves. On y apprend, avec de l’aide, que les sensations sont désagréables, mais pas dangereuses. Certains médicaments aident aussi. Un médecin écarte une fois les causes cardiaques, la thyroïde et d’autres causes."]},
            {"h": "Sous le capot", "ps": ["Une attaque de panique, c’est la réaction de lutte ou de fuite du corps à pleine puissance, sans vrai danger. On parle de trouble panique quand les attaques arrivent sans prévenir et qu’on vit dans la peur de la prochaine."]}],
        "sources": [["Gouvernement du Québec", _Q + "sante/sante-mentale/s-informer-sur-sante-mentale-et-troubles-mentaux/mieux-comprendre-troubles-mentaux/trouble-panique"], ["NIMH (en anglais)", "https://www.nimh.nih.gov/health/publications/panic-disorder-when-fear-overwhelms"]]},
    "burnout": {
        "title": "Épuisement professionnel",
        "lead": "Un moteur poussé à fond si longtemps qu’il a surchauffé.",
        "signs": ["Une fatigue qu’une fin de semaine ne répare pas", "De la distance ou du cynisme envers le travail", "L’impression de ne plus être efficace, même en travaillant fort", "L’angoisse du dimanche soir"],
        "next": ["Écrire une page pour le rendez-vous (en anglais)", "#workorder"],
        "folds": [
            {"h": "Quand consulter", "open": True, "ul": ["Vous n’arrivez plus à fonctionner au travail ou à la maison", "L’humeur basse déborde du travail", "Douleur à la poitrine, ou maladie après maladie"]},
            {"h": "Ce que vous pouvez essayer", "ul": ["Nommer la cause : la charge, le contrôle, la reconnaissance, l’équipe, la justice ou les valeurs.", "Négocier un changement concret au travail.", "Garder une vraie fin de journée.", "Refaire place à ce qui vous remplit, pas seulement à ce qui vous éteint."]},
            {"h": "Ce que font les professionnels", "ps": ["Un médecin vérifie s’il y a une dépression ou une cause physique, et peut prescrire un arrêt de travail. La thérapie aide à poser des limites. Ce sont les changements au travail qui comptent le plus."]},
            {"h": "Sous le capot", "ps": ["Pour l’Organisation mondiale de la Santé, l’épuisement professionnel vient d’un stress chronique au travail qui n’a pas été géré. Ce n’est pas classé comme une maladie. Il ressemble beaucoup à la dépression : il vaut la peine de vérifier les deux."]}],
        "sources": [["OMS (en anglais)", "https://www.who.int/news/item/28-05-2019-burn-out-an-occupational-phenomenon-international-classification-of-diseases"]]},
    "insomnia": {
        "title": "Insomnie",
        "lead": "Le lit est devenu un endroit où le moteur s’emballe au lieu de tourner au ralenti.",
        "signs": ["Du mal à s’endormir, à rester endormi, ou un réveil trop tôt", "Au moins trois nuits par semaine", "Regarder l’heure, couché, bien réveillé", "Redouter le moment d’aller au lit"],
        "next": ["Régler sa fenêtre de sommeil (en anglais)", "#toolbox/sleep_window"],
        "folds": [
            {"h": "Quand consulter", "open": True, "ul": ["Cela dure depuis trois mois", "Ronflements forts, souffle coupé la nuit ou somnolence le jour : cela peut être de l’apnée"]},
            {"h": "Ce que vous pouvez essayer", "ul": ["Se lever à la même heure tous les jours, même après une mauvaise nuit.", "Aller au lit seulement quand on a sommeil. Après une vingtaine de minutes éveillé, se lever et faire quelque chose d’ennuyant, avec peu de lumière.", "Pas de caféine après midi."]},
            {"h": "Ce que font les professionnels", "ps": ["La TCC de l’insomnie est le traitement de premier choix, avant les somnifères. Un médecin vérifie l’apnée du sommeil, les jambes sans repos et l’effet des médicaments."]},
            {"h": "Sous le capot", "ps": ["L’insomnie commence souvent par une période de stress, puis s’entretient toute seule. On passe de longues heures au lit à essayer de dormir, et le cerveau apprend que « lit » veut dire « éveillé et frustré »."]}],
        "sources": [["NHLBI (en anglais)", "https://www.nhlbi.nih.gov/health/insomnia"], ["NHS (en anglais)", "https://www.nhs.uk/conditions/insomnia/"]]},
    "adhd": {
        "title": "TDAH chez l’adulte",
        "lead": "Une attention et des freins qui obéissent à l’intérêt et à l’urgence, pas à l’importance.",
        "signs": ["Décrocher au milieu d’une page ou d’une conversation", "Des piles : de linge, d’onglets, de projets à moitié faits", "Des retards, et « où est passé l’après-midi? »", "Une agitation intérieure, même assis"],
        "next": ["Ouvrir la page TDAH (en anglais)", "#adhd"],
        "folds": [
            {"h": "Quand consulter", "open": True, "ul": ["Cela vous coûte un emploi, des études, de l’argent ou des relations", "Vous conduisez distrait ou prenez des risques sur un coup de tête", "Il y a aussi une humeur basse, de l’anxiété ou une consommation qui inquiète"]},
            {"h": "Ce que vous pouvez essayer", "ul": ["Rendre visible : ce qui n’est pas devant vous n’existe pas.", "Emprunter de l’urgence : une minuterie, ou quelqu’un à côté.", "Rapetisser le départ : les deux premières minutes sont les plus dures.", "Protéger le sommeil et l’exercice."]},
            {"h": "Ce que font les professionnels", "ps": ["Une personne qualifiée reprend votre histoire depuis l’enfance et utilise des questionnaires. Le traitement combine souvent des médicaments, une TCC adaptée et des ajustements au travail ou aux études."]},
            {"h": "Sous le capot", "ps": ["Le TDAH est une condition du neurodéveloppement : il commence dans l’enfance et il est en grande partie héréditaire. C’est pourquoi une même personne peut se concentrer six heures sur un sujet et oublier la facture d’électricité."]}],
        "sources": [["NIMH (en anglais)", "https://www.nimh.nih.gov/health/topics/attention-deficit-hyperactivity-disorder-adhd"], ["NHS (en anglais)", "https://www.nhs.uk/conditions/adhd-adults/"]]},
    "suicidal": {
        "title": "Idées suicidaires",
        "lead": "Quand la douleur dépasse les ressources du moment. Cet écart peut se refermer.",
        "signs": ["Penser que les autres seraient mieux sans vous", "Souhaiter s’endormir et ne pas se réveiller", "Se sentir pris au piège, ou être un fardeau", "Faire des plans, donner ses choses, dire adieu"],
        "next": ["Voir les lignes d’aide", "#fr/help"],
        "folds": [
            {"h": "Maintenant", "open": True, "ps": ["Si vous avez un plan, ou si vous risquez de passer à l’acte, appelez le 911 ou une ligne d’aide tout de suite. Vous n’avez pas à bien l’expliquer."], "help": True, "help_text": "Aide maintenant"},
            {"h": "Passer la prochaine heure", "ul": ["Le dire à quelqu’un aujourd’hui.", "Mettre de la distance entre vous et ce qui pourrait vous blesser.", "Écrire un plan de sécurité : signes, choses qui aident, personnes à appeler.", "Viser la prochaine heure, pas la prochaine année."],
             "links": [["Plan de sécurité (en anglais)", "#toolbox/safety_plan"]]},
            {"h": "Si vous vous inquiétez pour quelqu’un", "ps": ["Posez la question clairement. Demander « Est-ce que tu penses au suicide? » ne met pas l’idée dans la tête de quelqu’un, et cela soulage souvent."]},
            {"h": "Sous le capot", "ps": ["Ces idées viennent souvent d’une douleur insupportable et d’une perte d’espoir. Elles montent et redescendent, souvent en quelques heures."]}],
        "sources": [["suicide.ca", "https://suicide.ca/"], ["9-8-8", "https://988.ca/fr"], ["NIMH (en anglais)", "https://www.nimh.nih.gov/health/topics/suicide-prevention"]]},
}
ORDER = ["depression", "gad", "panic", "burnout", "insomnia", "adhd"]

PAGES = {
    "home": {
        "title": "Le manuel de votre esprit",
        "lead": "Une lumière s’est allumée? Prenez une chose à la fois.",
        "links": [["J’ai besoin d’aide maintenant", "#fr/help", "Les lignes, jour et nuit"], ["Se garder en sécurité", "#fr/safety", ""]]
                 + [[MANUAL[k]["title"], "#fr/manual/" + k, ""] for k in ORDER],
        "folds": [
            {"h": "Ce qui est traduit", "ps": ["Cette page, les lignes d’aide, la page de sécurité, sept fiches du manuel, et deux questionnaires dans leur version officielle en français du Canada : le PHQ-9 et le GAD-7.",
                "Le reste est en anglais. Les autres questionnaires publiés (PC-PTSD-5, AUDIT-C, ASRS) y restent aussi, parce que nous n’avons pas confirmé de version française officielle que nous avons le droit d’afficher."]},
            {"h": "Est-ce un diagnostic?", "ps": ["Non. Personne ici n’est médecin. Ce site sert à réfléchir sur soi. Il ne donne pas d’avis médical, et il ne remplace pas une personne professionnelle qui vous rencontre."]},
            {"h": "Qui voit ce que j’écris?", "ps": ["Personne. Sans compte, vos réponses disparaissent quand vous fermez l’onglet, sauf si vous demandez de les garder sur cet appareil. On peut tout effacer d’un seul geste."], "links": [["Conçu pour rester privé (en anglais)", "#private"]]}],
        "sources": []},
    "help": {
        "title": "Trouver de l’aide",
        "lead": "Il n’y a pas de « pas assez grave » pour appeler.",
        "folds": [
            {"h": "Trouver un suivi gratuit au Québec", "ps": ["Composez le 811, option 2, pour parler à une personne qui intervient en santé psychosociale. C’est gratuit et confidentiel, jour et nuit.",
                "Vous pouvez aussi demander à votre CLSC, à votre groupe de médecine de famille ou là où vous étudiez. Le programme québécois pour les troubles mentaux (PQPTM) va des autosoins à la psychothérapie."],
             "links": [["Info-Social 811", _Q + "sante/trouver-une-ressource/info-social-811"]]},
            {"h": "Sans médecin de famille", "ps": ["Le Guichet d’accès à la première ligne (GAP) vous dirige vers un service de santé : formulaire en ligne, ou 811, option 3."], "links": [["Le GAP", _Q + "sante/trouver-une-ressource/guichet-acces-premiere-ligne"]]},
            {"h": "Au privé", "ps": ["Une rencontre de 50 minutes coûte habituellement de 120 $ à 180 $, selon l’Ordre des psychologues du Québec. Vérifiez d’abord votre assurance : la plupart des régimes collectifs en paient au moins une partie."], "links": [["Ordre des psychologues du Québec", "https://www.ordrepsy.qc.ca/combien-ca-coute"]]}],
        "sources": [["Gouvernement du Québec", _Q + "sante/trouver-une-ressource/info-social-811"], ["Ordre des psychologues du Québec", "https://www.ordrepsy.qc.ca/combien-ca-coute"]]},
    "safety": {
        "title": "Se garder en sécurité",
        "lead": "Visez la prochaine heure. C’est assez.",
        "folds": [
            {"h": "Si le danger est maintenant", "open": True, "ps": ["Appelez le 911, ou allez à l’urgence la plus proche. Si vous le pouvez, demandez à quelqu’un de rester avec vous."], "help": True, "help_text": "Aide maintenant"},
            {"h": "Mettre de la distance", "ps": ["Éloignez ce qui pourrait vous blesser : médicaments, armes, objets. Donnez-les à quelqu’un, ou changez de pièce. Une grande partie des crises passe si on gagne du temps."]},
            {"h": "Écrire un plan", "ul": ["Mes signes que ça monte", "Ce qui m’aide un peu, seul", "Les personnes et les endroits qui me changent les idées", "Qui je peux appeler, avec le numéro", "Ce que j’éloigne de moi"],
             "links": [["Remplir le plan (en anglais)", "#toolbox/safety_plan"]]},
            {"h": "Si quelqu’un vous fait peur à la maison", "ps": ["La violence n’est pas de votre faute. SOS violence conjugale répond jour et nuit au 1 800 363-9010, ou par texto au 438-601-1211. En danger, appelez le 911."]}],
        "sources": [["suicide.ca", "https://suicide.ca/"], ["SOS violence conjugale", "https://sosviolenceconjugale.ca/"]]},
}

# The official French (Canada) versions from phqscreeners.com (Pfizer): "No permission is required to reproduce,
# translate, display or distribute." WORD FOR WORD: never edit, not even the punctuation.
SCANS = {
    "phq9": {"name": "PHQ-9, l’humeur", "intro": "Au cours des deux dernières semaines, à quelle fréquence avez-vous été dérangé(e) par les problèmes suivants?",
             "options": ["Jamais", "Plusieurs jours", "Plus de sept jours", "Presque tous les jours"],
             "items": ["Peu d’intérêt ou de plaisir à faire des choses", "Se sentir triste, déprimé(e) ou désespéré(e)", "Difficultés à s’endormir ou à rester endormi(e), ou trop dormir",
                       "Se sentir fatigué(e) ou avoir peu d’énergie", "Peu d’appétit ou trop manger",
                       "Mauvaise perception de vous-même — ou vous pensez que vous êtes un perdant ou que vous n’avez pas satisfait vos propres attentes ou celles de votre famille",
                       "Difficultés à se concentrer sur des choses telles que lire le journal ou regarder la télévision",
                       "Vous bougez ou parlez si lentement que les autres personnes ont pu le remarquer. Ou au contraire — vous êtes si agité(e) que vous bougez beaucoup plus que d’habitude",
                       "Vous avez pensé que vous seriez mieux mort(e) ou pensé à vous blesser d’une façon ou d’une autre"],
             "bands": ["minimal", "léger", "modéré", "modérément sévère", "sévère"],
             "credit": "Mis au point par les Drs Robert L. Spitzer, Janet B. Williams et Kurt Kroenke et collègues, et une bourse d’étude de Pfizer Inc. Version officielle en français du Canada, phqscreeners.com."},
    "gad7": {"name": "GAD-7, l’inquiétude", "intro": "Au cours des 14 derniers jours, à quelle fréquence avez-vous été dérangé(e) par les problèmes suivants?",
             "options": ["Jamais", "Plusieurs jours", "Plus de la moitié des jours", "Presque tous les jours"],
             "items": ["Sentiment de nervosité, d’anxiété ou de tension", "Incapable d’arrêter de vous inquiéter ou de contrôler vos inquiétudes", "Inquiétudes excessives à propos de tout et de rien",
                       "Difficulté à se détendre", "Agitation telle qu’il est difficile de rester tranquille", "Devenir facilement contrarié(e) ou irritable", "Avoir peur que quelque chose d’épouvantable puisse arriver"],
             "bands": ["minimal", "léger", "modéré", "sévère"],
             "credit": "Mis au point par les Drs Robert L. Spitzer, Janet B. Williams et Kurt Kroenke et collègues, et une bourse d’étude de Pfizer Inc. Version officielle en français du Canada, phqscreeners.com."},
}


def keys():
    return ["home", "help", "safety"] + ["manual/" + k for k in MANUAL]


def page(key):
    head, _, rest = key.partition("/")
    return MANUAL.get(rest) if head == "manual" else PAGES.get(key)

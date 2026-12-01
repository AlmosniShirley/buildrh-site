import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from partials import page, contact_form, CONTACT_ASIDE, SITE
from blocks import *
from guides import RPO as G_RPO, STARTUP as G_STARTUP, NEURO as G_NEURO

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + "\n</script>\n"

ORG = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": SITE + "/#org",
    "name": "BUILD RH",
    "url": SITE + "/",
    "image": SITE + "/assets/og-image.jpg",
    "logo": SITE + "/assets/logo/buildrh-logo-couleur.png",
    "sameAs": [SHIRLEY_LI, "https://www.youtube.com/@TDArHH", "https://prompt-humain.ghost.io/", "https://github.com/AlmosniShirley", CAP_SITE],
    "email": "shirley.chiche@buildrh.co",
    "description": "Conseil en stratégie des talents et transformation du travail : de la stratégie au recrutement (rôles critiques, décisions RH objectivées, recrutement) et accompagnement des transitions professionnelles sensibles (CAP Bascule).",
    "areaServed": {"@type": "Country", "name": "France"},
    "address": {"@type": "PostalAddress", "addressLocality": "Paris", "addressCountry": "FR"},
    "inLanguage": "fr",
    "founder": {"@type": "Person", "name": "Shirley Almosni Chiche", "jobTitle": "Consultante en stratégie des talents et transformation du travail, fondatrice de BUILD RH",
                "sameAs": [SHIRLEY_LI, "https://github.com/AlmosniShirley", "https://prompt-humain.ghost.io/"]},
    "knowsAbout": ["Stratégie des talents", "Transformation du travail", "Performance managériale", "Clarification des rôles", "Talent review", "Recrutement tech", "RPO", "Process de recrutement", "Transitions professionnelles", "IA et travail"],
    "hasOfferCatalog": {
        "@type": "OfferCatalog", "name": "Offres BUILD RH",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "BUILD RH — De la stratégie au recrutement", "serviceType": "Conseil en stratégie des talents et recrutement",
             "description": "Une méthode en cinq temps : Stratégie, Capacités, Rôles, Recrutement et Ancrage. Partir de ce que l'organisation doit réussir, puis descendre jusqu'au recrutement."}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "CAP Bascule", "serviceType": "Accompagnement des transitions professionnelles",
             "description": "Accompagnement externe et confidentiel, financé par l'entreprise : CAP Clarifier, CAP Traverser, CAP Rebond."}},
        ],
    },
}

def crumbs(name, path):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]})

def cta_band(title, text, primary, secondary=None, cap=False):
    cls = "cta-band cap-band" if cap else "cta-band"
    sec = f'<a class="btn btn-outline" href="{secondary[1]}">{secondary[0]}</a>' if secondary else ""
    btn = "btn-ink" if cap else "btn-build"
    return f"""<section class="{cls}">
  <div class="wrap">
    <h2>{title}</h2>
    <p>{text}</p>
    <div class="cta-row"><a class="btn {btn}" href="{primary[1]}">{primary[0]} <span class="arrow" aria-hidden="true">→</span></a>{sec}</div>
  </div>
</section>"""

CTA_BUILD = '<a class="btn btn-build" href="/contact.html?besoin=recrutement">Parler d\'un enjeu de talents ou de recrutement <span class="arrow" aria-hidden="true">→</span></a>'
CTA_CAP = '<a class="btn btn-cap" href="/contact.html?besoin=situation">Parler d\'une situation sensible <span class="arrow" aria-hidden="true">→</span></a>'

# =====================================================================
# ACCUEIL
# =====================================================================
index_body = f"""<main id="main">

<!-- HERO -->
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow">Stratégie des talents &amp; transformation du travail</span>
      <h1>Sécuriser les moments où une équipe gagne ou perd de la vitesse.</h1>
      <p class="lead">J'aide les dirigeants, DRH et managers à transformer leurs enjeux de croissance, d'organisation et de performance en décisions talent concrètes&nbsp;: clarifier les rôles, faire entrer les bonnes personnes, objectiver les décisions et traiter les situations où une relation de travail ne tient plus comme prévu.</p>
      <div class="cta-row">
        <a class="btn btn-build" href="/build-rh.html">Recruter sans ralentir <span class="arrow" aria-hidden="true">→</span></a>
        <a class="btn btn-cap" href="/cap-bascule.html">Gérer une situation sensible <span class="arrow" aria-hidden="true">→</span></a>
      </div>
      <p class="secondary"><a class="link-arrow" href="#strategie-talents">Stratégie des talents <span aria-hidden="true">↓</span></a> · <a class="link-arrow" href="#cas-clients">Voir les cas clients <span aria-hidden="true">↓</span></a></p>
    </div>
    <aside class="trajectory" aria-label="Où interviennent BUILD RH et CAP Bascule">
      <span class="kicker">La vie d'une relation de travail</span>
      <ol class="traj-list">
        <li class="build"><span class="step">Un besoin s'ouvre</span><span class="who">Poste à créer, équipe à construire</span></li>
        <li class="build"><span class="step">Sourcing, entretiens, closing</span><span class="who">Le bon profil, sans baisser la barre</span></li>
        <li class="build"><span class="step">Prise de poste</span><span class="who">Ce qui a été promis rencontre le réel</span></li>
        <li class="cap pivot"><span class="step">La relation bascule</span><span class="who">Doute, tension, période d'essai incertaine</span></li>
        <li class="cap"><span class="step">Décider et traverser</span><span class="who">Rester, ajuster, partir ou rebondir</span></li>
      </ol>
      <div class="traj-legend"><span class="tag tag-build">BUILD RH · l'entrée</span><span class="tag tag-cap">CAP Bascule · le maintien et la sortie</span></div>
    </aside>
  </div>
</section>

<!-- 0. STRATÉGIE DES TALENTS -->
<section class="section" id="strategie-talents" aria-labelledby="strat-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Stratégie des talents</span>
      <h2 id="strat-title">Les organisations ne manquent pas seulement de candidats.</h2>
      <p class="lead">Elles manquent souvent de clarté sur les rôles critiques, les compétences réellement nécessaires et les décisions à prendre pour exécuter leur stratégie. J'aide les dirigeants, DRH et managers à sécuriser ces moments de tension.</p>
    </div>
    <div class="grid grid-4">
      <div class="card"><h3>Clarifier les rôles</h3><p>Les rôles critiques, les attentes de contribution et les compétences réellement nécessaires.</p></div>
      <div class="card"><h3>Objectiver les décisions</h3><p>Des critères partagés, des scorecards et des rituels de calibration, pour décider sur des faits.</p></div>
      <div class="card"><h3>Relier RH et business</h3><p>Des priorités talent alignées sur les besoins de croissance et de transformation.</p></div>
      <div class="card"><h3>Accompagner les managers</h3><p>Dans les situations de recrutement, de performance et d'évolution des compétences.</p></div>
    </div>
    <blockquote class="pull-quote">Le recrutement n'est pas une fonction support isolée. C'est un levier de capacité d'exécution. La bonne question n'est pas seulement «&nbsp;qui pouvons-nous recruter&nbsp;?&nbsp;», mais «&nbsp;quelles capacités l'organisation doit-elle construire, dans quel ordre et avec quel niveau de preuve&nbsp;?&nbsp;»</blockquote>
    <div class="note"><strong>Un point d'entrée&nbsp;: le diagnostic talents.</strong> Pour dirigeants et DRH&nbsp;: rôles critiques, talent review, points de friction et feuille de route à 90 jours. <a class="link-arrow build" href="/contact.html?besoin=recrutement">En parler</a></div>
    <p class="muted mt-m">Deux dispositifs concrets prolongent ce travail&nbsp;: la <a class="link-arrow build" href="/build-rh.html">méthode BUILD RH</a>, de la stratégie jusqu'au recrutement, et <strong>CAP Bascule</strong> quand une relation de travail ne tient plus comme prévu.</p>
  </div>
</section>

<!-- 1. LES DEUX MOMENTS CRITIQUES -->
<section class="section" id="moments" aria-labelledby="moments-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Deux moments critiques</span>
      <h2 id="moments-title">Où en est votre équipe aujourd'hui&nbsp;?</h2>
    </div>
    <div class="grid grid-2">
      <article class="card moment build">
        <span class="tag tag-build">BUILD RH</span>
        <h3>Faire entrer les bonnes personnes</h3>
        <p>Votre équipe doit grandir, mais vous ne voulez ni ralentir la roadmap ni baisser la barre sur les profils recrutés.</p>
        <p class="when">De la stratégie au recrutement · rôles critiques, profils tech et stratégiques</p>
        <div class="card-foot"><a class="btn btn-build" href="/build-rh.html">Découvrir la méthode <span class="arrow" aria-hidden="true">→</span></a></div>
      </article>
      <article class="card moment cap">
        <span class="tag tag-cap">CAP Bascule</span>
        <h3>Gérer une relation de travail qui bascule</h3>
        <p>Une prise de poste ne fonctionne pas, une tension s'installe, une période d'essai devient incertaine ou un départ doit être préparé.</p>
        <p class="when">Accompagnement externe et confidentiel · financé par l'entreprise · de 7 jours à 6 semaines</p>
        <div class="card-foot"><a class="btn btn-cap" href="/cap-bascule.html">Découvrir CAP Bascule <span class="arrow" aria-hidden="true">→</span></a></div>
      </article>
    </div>
  </div>
</section>

<!-- 2. LE COÛT DE L'INACTION -->
<section class="section" aria-labelledby="cout-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Le coût de l'inaction</span>
      <h2 id="cout-title">Ce qu'on laisse en attente finit par coûter de la vitesse.</h2>
      <p class="lead">Ces coûts, toutes les organisations en croissance les connaissent. Ils sont simplement rarement regardés ensemble.</p>
    </div>
    <div class="costs">
      <div class="cost"><span class="num">01</span><h3>Un poste vacant</h3><p>La roadmap attend. Les autres absorbent la charge, les arbitrages se repoussent.</p></div>
      <div class="cost"><span class="num">02</span><h3>Un mauvais casting</h3><p>Du temps, de l'énergie managériale et de la crédibilité dépensés pour un recrutement qui ne tient pas.</p></div>
      <div class="cost"><span class="num">03</span><h3>Une situation non traitée</h3><p>Elle finit par mobiliser le management, les RH et l'équipe, bien au-delà de la personne concernée.</p></div>
      <div class="cost"><span class="num">04</span><h3>Un départ subi ou conflictuel</h3><p>Il entame la confiance de celles et ceux qui restent, et la marque employeur.</p></div>
    </div>
  </div>
</section>

<!-- 3. BUILD RH -->
<section class="section alt" id="build-rh" aria-labelledby="build-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">BUILD RH · la méthode</span>
      <h2 id="build-title">De la stratégie au recrutement.</h2>
      <p class="lead">Pour les dirigeants, DRH et managers d'organisations en croissance ou en transformation&nbsp;: une vision stratégique en amont, dans l'organisation, jusqu'à l'entrée des bonnes personnes.</p>
    </div>
    <p class="muted" style="max-width:70ch;margin-top:-6px">{METHOD_SIGNATURE}</p>
    {METHODE_SHORT}
    <div class="section-foot cta-row">{CTA_BUILD}<a class="link-arrow" href="/build-rh.html">Découvrir la méthode</a></div>
  </div>
</section>

<!-- 4. CAP BASCULE -->
<section class="section cap-zone" id="cap-bascule" aria-labelledby="cap-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker" style="color:var(--cap)">CAP Bascule · la stratégie à la sortie et au maintien</span>
      <h2 id="cap-title">Quand le travail ne tient plus comme avant.</h2>
      <p class="lead">Clarifier une situation professionnelle sensible, décider de la suite et traverser la transition proprement. L'entreprise finance l'accompagnement&nbsp;; la personne bénéficie d'un espace externe, confidentiel et neutre.</p>
      <p class="muted mt-s">Co-porté par Shirley Almosni Chiche et Coralie Nohel.</p>
    </div>
    {PARCOURS}
    {PRINCIPLES}
    {ISNOT}
    <div class="section-foot cta-row">{CTA_CAP}<a class="link-arrow cap" href="/cap-bascule.html">Tout sur CAP Bascule</a></div>
  </div>
</section>

<!-- 5. LA SYNERGIE -->
<section class="section" aria-labelledby="synergie-title">
  <div class="wrap">
    <span class="kicker">Pourquoi les deux</span>
    <h2 id="synergie-title" class="synergy-quote"><span>Un recrutement ne se termine pas le jour de la signature.</span> <span>Une situation de départ ne commence pas toujours le jour de la rupture.</span></h2>
    <p class="lead mt-m">Les deux offres restent distinctes&nbsp;: vous choisissez la porte d'entrée qui correspond à votre situation. Mais elles se répondent.</p>
    <div class="bridges">
      <div class="bridge">
        <div class="route"><span class="tag tag-build">BUILD RH</span><span class="to" aria-hidden="true">→</span><span class="sr-only">mène vers</span><span class="tag tag-cap">CAP Bascule</span></div>
        <p><strong>Quand une prise de poste ne fonctionne pas.</strong> Si un recrutement ou une relation de travail se dégrade, CAP Bascule donne un cadre pour clarifier la situation plutôt que de la laisser s'enliser.</p>
      </div>
      <div class="bridge">
        <div class="route"><span class="tag tag-cap">CAP Bascule</span><span class="to" aria-hidden="true">→</span><span class="sr-only">mène vers</span><span class="tag tag-build">BUILD RH</span></div>
        <p><strong>Quand un poste doit être remplacé.</strong> BUILD RH reprend le recrutement avec les enseignements de la situation précédente&nbsp;: ce qui était promis, ce qui manquait, ce qu'il faut vérifier autrement. Toujours dans le respect du cadre de confidentialité convenu.</p>
      </div>
    </div>
  </div>
</section>

<!-- 6. CAS CLIENTS -->
<section class="section alt" id="cas-clients" aria-labelledby="cas-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Cas clients</span>
      <h2 id="cas-title">Biggest achievements</h2>
      <p class="lead">Six missions BUILD RH, avec le contexte, le besoin, l'intervention et le résultat.</p>
    </div>
    {cases_grid()}
    <div class="section-foot"><a class="link-arrow build" href="/cas-clients.html">Cas clients et recommandations <span aria-hidden="true">→</span></a></div>
  </div>
</section>

<!-- 7. MÉTHODE -->
<section class="section" id="methode" aria-labelledby="methode-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Méthode</span>
      <h2 id="methode-title">Comment ça marche</h2>
      <p class="lead">Avant toute exécution, nous définissons ensemble le problème à résoudre, les objectifs et les impacts attendus.</p>
    </div>
    {RPO_STEPS}
    <div class="method-cap">{METHOD.split('<div class="method-cap">')[1]}
  </div>
</section>

<!-- 8. À PROPOS -->
<section class="section alt" id="a-propos" aria-labelledby="apropos-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">À propos</span>
      <h2 id="apropos-title">Qui intervient</h2>
    </div>
    <div class="people">
      {person_shirley()}
      {PERSON_CORALIE}
    </div>
    <h3 class="compare-title">Ce qu'en disent celles et ceux qui ont travaillé avec Shirley</h3>
    {quotes(3)}
    <div class="section-foot"><a class="link-arrow build" href="/a-propos.html#recommandations">Lire les 12 recommandations <span aria-hidden="true">→</span></a></div>
  </div>
</section>

<!-- 8 bis. ARTICLES -->
<section class="section" id="articles" aria-labelledby="articles-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Prompt Humain, le blog</span>
      <h2 id="articles-title">Derniers articles</h2>
      <p class="lead">Entretiens et réflexions sur l'IA, l'organisation du travail et la neurodiversité.</p>
    </div>
    __POSTS_HOME__
    <div class="section-foot"><a class="link-arrow build" href="https://prompt-humain.ghost.io/" rel="noopener">Tous les articles <span aria-hidden="true">↗</span></a></div>
  </div>
</section>

<!-- 8 ter. ENGAGEMENT NEUROATYPIE -->
<section class="section alt" id="engagement" aria-labelledby="engagement-title">
  <div class="wrap engage">
    <div>
      <span class="kicker">Notre engagement</span>
      <h2 id="engagement-title" style="font-size:clamp(1.8rem,3.6vw,2.5rem)">Inclure les personnes neuroatypiques</h2>
      <p class="lead mt-s">Près de 15 à 20&nbsp;% de la population présente un fonctionnement neurologique atypique. Pourtant, le monde du travail reste encore largement pensé pour un modèle unique.</p>
      <p>Les talents ne rentrent pas tous dans les mêmes cases, et c'est une chance. Sur la chaîne YouTube <strong>TDArH</strong>, nous partageons des décryptages concrets, des retours d'expérience et des conseils pratiques pour les recruteurs et les managers&nbsp;: lever les freins invisibles et créer un environnement de travail où chaque cerveau peut s'épanouir.</p>
      <p><a class="link-arrow build" href="https://www.youtube.com/@TDArHH" rel="noopener">Voir la chaîne TDArH <span aria-hidden="true">↗</span></a></p>
    </div>
    <div class="videos">
      <a class="video" href="https://www.youtube.com/watch?v=25oq2fsg19Y" rel="noopener">
        <span class="thumb"><img src="https://i.ytimg.com/vi/25oq2fsg19Y/hqdefault.jpg" alt="" loading="lazy" decoding="async"><span class="play" aria-hidden="true"></span></span>
        <span class="meta"><span class="t">TDAH et IA&nbsp;: coup de pouce ou piège à dispersion&nbsp;?</span><span class="d">16 nov. 2026 · YouTube</span></span>
      </a>
      <a class="video" href="https://www.youtube.com/watch?v=iFMWrAi9kXc" rel="noopener">
        <span class="thumb"><img src="https://i.ytimg.com/vi/iFMWrAi9kXc/hqdefault.jpg" alt="" loading="lazy" decoding="async"><span class="play" aria-hidden="true"></span></span>
        <span class="meta"><span class="t">Pourquoi j'ai créé cette chaîne et ce que vous allez y trouver</span><span class="d">16 nov. 2026 · YouTube</span></span>
      </a>
      <a class="video" href="https://www.youtube.com/watch?v=NdwOnmA5jk0" rel="noopener">
        <span class="thumb"><img src="https://i.ytimg.com/vi/NdwOnmA5jk0/hqdefault.jpg" alt="" loading="lazy" decoding="async"><span class="play" aria-hidden="true"></span></span>
        <span class="meta"><span class="t">Recrutement&nbsp;: vous éliminez peut-être les bons profils&nbsp;!</span><span class="d">15 nov. 2026 · YouTube</span></span>
      </a>
    </div>
  </div>
</section>

<!-- 9. CONTACT -->
<section class="section" id="contact" aria-labelledby="contact-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Contact</span>
      <h2 id="contact-title">Par quoi voulez-vous commencer&nbsp;?</h2>
    </div>
    <div class="contact-grid">
      {CONTACT_ASIDE}
      {contact_form("form-home")}
    </div>
  </div>
</section>

</main>"""

# =====================================================================
# BUILD RH
# =====================================================================
build_body = f"""<main id="main">
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">BUILD RH · La méthode</span>
    <h1>De la stratégie au recrutement&nbsp;: <em>une méthode en cinq temps.</em></h1>
    <p class="lead">{METHOD_SIGNATURE}</p>
    <div class="cta-row">{CTA_BUILD}<a class="link-arrow build" href="#methode-detail">Voir la méthode <span aria-hidden="true">↓</span></a></div>
    <aside class="tldr" aria-label="En bref">
      <span class="kicker">En bref</span>
      <ul>
        <li>On part de la stratégie et de l'organisation, pas d'une fiche de poste.</li>
        <li>Cinq temps&nbsp;: Stratégie, Capacités, Rôles, Recrutement et Ancrage.</li>
        <li>Les recrutements avancent pendant que les rôles, les critères et les décisions se clarifient.</li>
      </ul>
    </aside>
  </div>
</section>

<section class="section" aria-labelledby="quoi-title">
  <div class="wrap two-col">
    <div>
      <span class="kicker">L'approche</span>
      <h2 id="quoi-title" style="font-size:clamp(1.8rem,3.6vw,2.5rem)">La bonne question n'est pas seulement «&nbsp;qui recruter&nbsp;?&nbsp;»</h2>
      <p class="lead mt-s">C'est «&nbsp;quelles capacités l'organisation doit-elle construire, dans quel ordre et avec quel niveau de preuve&nbsp;?&nbsp;»</p>
    </div>
    <div>
      <p class="mt-0"><strong>La méthode relie&nbsp;:</strong></p>
      <ul class="checklist">
        <li>la <strong>stratégie</strong> et les priorités de l'organisation&nbsp;;</li>
        <li>les <strong>capacités</strong> et les rôles critiques à construire&nbsp;;</li>
        <li>la <strong>clarification des rôles</strong> et des critères de décision&nbsp;;</li>
        <li>le <strong>recrutement</strong> des bonnes personnes&nbsp;;</li>
        <li>l'<strong>ancrage</strong> des pratiques auprès de vos managers.</li>
      </ul>
    </div>
  </div>
  <div class="wrap">
    <blockquote class="pull-quote">Le recrutement n'est pas une fonction support isolée. C'est un levier de capacité d'exécution.</blockquote>
  </div>
</section>

<section class="section alt" id="methode-detail" aria-labelledby="dims-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Ce que fait Shirley, concrètement</span>
      <h2 id="dims-title">Stratégie, Capacités, Rôles, Recrutement, Ancrage</h2>
      <p class="lead">Une vision stratégique en amont, dans l'organisation, jusqu'à l'entrée des bonnes personnes.</p>
    </div>
    {METHODE}
    <h3 class="compare-title" id="deroule">Comment se déroule l'intervention</h3>
    <p class="muted" style="max-width:70ch;margin-top:-8px">Les cinq temps ci-dessus, dans l'ordre où ils interviennent.</p>
    {RPO_STEPS}
    {STACK}
  </div>
</section>

<section class="section" id="impact" aria-labelledby="change-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">L'impact</span>
      <h2 id="change-title">Ce qui doit avoir changé à la fin</h2>
      <p class="lead">Les objectifs sont définis ensemble au démarrage. Trois résultats comptent dans la plupart des interventions&nbsp;:</p>
    </div>
    {CHANGE}
  </div>
</section>

<section class="section alt" aria-labelledby="sit-title">
  <div class="wrap two-col">
    <div>
      <span class="kicker">Pour qui</span>
      <h2 id="sit-title" style="font-size:clamp(1.8rem,3.6vw,2.5rem)">Vous reconnaissez-vous&nbsp;?</h2>
      <p class="lead mt-s">Pour les dirigeants, DRH et managers d'organisations en croissance ou en transformation.</p>
    </div>
    <ul class="checklist">
      <li>La stratégie évolue, mais les rôles et les compétences ne suivent pas.</li>
      <li>On ne sait pas clairement quels rôles sont critiques, ni dans quel ordre les pourvoir.</li>
      <li>La roadmap attend des recrutements qui n'avancent pas.</li>
      <li>Les managers passent plus de temps en entretiens qu'avec leur équipe.</li>
      <li>Le niveau des recrutements dépend de qui fait passer les entretiens.</li>
      <li>Une équipe doit être construite, parfois from scratch, ou des profils rares sont à recruter.</li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="bcas-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Preuves de terrain</span>
      <h2 id="bcas-title">Trois missions parmi d'autres</h2>
    </div>
    {cases_grid(["Sunday", "Pix", "DeepReach"])}
    <div class="section-foot"><a class="link-arrow build" href="/cas-clients.html">Voir les six cas clients <span aria-hidden="true">→</span></a></div>
  </div>
</section>

<section class="section alt" aria-labelledby="bfaq-title">
  <div class="wrap narrow">
    <div class="section-head"><span class="kicker">Questions fréquentes</span><h2 id="bfaq-title">Avant de se parler</h2></div>
    <div class="faq">
      <details><summary>Faut-il passer par les cinq temps&nbsp;?</summary><p>Non. On peut commencer par la stratégie et les rôles critiques, sans recrutement immédiat, ou entrer directement par un recrutement prioritaire. Le premier échange sert à choisir le bon point de départ.</p></details>
      <details><summary>Peut-on commencer par un diagnostic&nbsp;?</summary><p>Oui. Le diagnostic talents s'adresse aux dirigeants et DRH&nbsp;: rôles critiques, talent review, points de friction et feuille de route à 90 jours.</p></details>
      <details><summary>Comment l'intervention est-elle définie&nbsp;?</summary><p>Nous définissons ensemble le problème à résoudre, les résultats attendus, le périmètre, la durée et les indicateurs de suivi, avant tout démarrage.</p></details>
      <details><summary>L'immersion se fait-elle sur site&nbsp;?</summary><p>Lorsque c'est pertinent, oui. L'objectif est d'être au plus près de vos équipes pour comprendre comment les décisions se prennent réellement.</p></details>
      <details><summary>Peut-on faire appel à BUILD RH uniquement pour le process de recrutement&nbsp;?</summary><p>Oui&nbsp;: conception, amélioration ou audit du process, et accompagnement des managers et des équipes.</p></details>
      <details><summary>Quels profils recrutez-vous&nbsp;?</summary><p>Des profils tech, produit et stratégiques&nbsp;: développeurs backend, frontend, fullstack et mobile, DevOps, sécurité (RSSI, Head of Security), data (Analytics Engineer), Product Owners et Product Managers, Engineering Managers.</p></details>
    </div>
  </div>
</section>

{cta_band("Un rôle à clarifier, un recrutement à lancer&nbsp;?", "Décrivez le contexte en quelques lignes. Le premier échange sert à comprendre l'enjeu et à choisir le bon point de départ.", ("Parler de votre besoin", "/contact.html?besoin=recrutement"))}
</main>"""

# =====================================================================
# CAP BASCULE
# =====================================================================
cap_body = f"""<main id="main">
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">CAP Bascule · la stratégie à la sortie et au maintien</span>
    <h1>Quand le travail <em>ne tient plus comme avant.</em></h1>
    <p class="lead">Clarifier une situation professionnelle sensible, décider de la suite et traverser la transition proprement. Un accompagnement externe et confidentiel, financé par l'entreprise, pour la personne concernée.</p>
    <div class="cta-row">{CTA_CAP}<a class="btn btn-outline" href="{CAP_SITE}" rel="noopener">Site CAP Bascule <span aria-hidden="true">↗</span></a></div>
    <aside class="tldr cap" aria-label="En bref">
      <span class="kicker">En bref</span>
      <ul>
        <li>Un accompagnement externe et confidentiel, quand une relation de travail ne tient plus comme prévu.</li>
        <li>L'entreprise finance, la personne est accompagnée. Ce n'est ni une thérapie, ni un conseil juridique.</li>
        <li>Trois parcours&nbsp;: CAP Clarifier (7 à 10 jours), CAP Traverser et CAP Rebond (3 à 6 semaines).</li>
      </ul>
    </aside>
    <p class="muted mt-m">Co-porté par Shirley Almosni Chiche et Coralie Nohel.</p>
  </div>
</section>

<section class="section" aria-labelledby="csit-title">
  <div class="wrap two-col">
    <div>
      <span class="kicker">Les situations</span>
      <h2 id="csit-title" style="font-size:clamp(1.8rem,3.6vw,2.5rem)">Une relation de travail qui bascule</h2>
      <p class="lead mt-s">Ces situations sont difficiles à traiter de l'intérieur&nbsp;: chacun a sa version, personne n'est neutre, et l'urgence finit par décider à votre place.</p>
    </div>
    <ul class="checklist cap">
      <li>Une prise de poste ne correspond pas à la promesse.</li>
      <li>Une personne doute, s'épuise ou ne se projette plus.</li>
      <li>Les attentes, les priorités ou les moyens restent flous.</li>
      <li>La relation avec le manager ou l'équipe se dégrade.</li>
      <li>Une fin de période d'essai se prépare.</li>
      <li>Un départ après plusieurs années doit être accompagné.</li>
      <li>Une personne doit reconstruire la suite après une rupture professionnelle.</li>
    </ul>
  </div>
</section>

<section class="section cap-zone" aria-labelledby="temps-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Le cadre</span>
      <h2 id="temps-title">Un accompagnement en quatre temps</h2>
      <p class="lead">Pas de checklist&nbsp;: chaque étape doit permettre une clarification, une conversation ou une décision.</p>
    </div>
    <ol class="steps4">
      <li><strong>Cadrer</strong><p>Poser la situation, la question à résoudre, les personnes concernées et les règles de confidentialité.</p></li>
      <li><strong>Éclairer</strong><p>Donner à la personne un espace externe pour distinguer les faits, les ressentis et les options.</p></li>
      <li><strong>Décider</strong><p>Faire émerger une direction réaliste&nbsp;: rester, ajuster, partir ou rebondir. Sans décider uniquement sous pression.</p></li>
      <li><strong>Traverser</strong><p>Transformer la décision en étapes concrètes&nbsp;: conversation avec le manager, sortie, transition ou rebond.</p></li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="parc-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Les parcours</span>
      <h2 id="parc-title">Une seule porte d'entrée, trois parcours possibles</h2>
      <p class="lead">Vous n'avez pas à choisir un parcours avant de nous appeler. Le parcours se dessine pendant le cadrage. Périmètre, livrables, confidentialité et prix sont définis avant le démarrage.</p>
    </div>
    {PARCOURS}
  </div>
</section>

<section class="section alt" aria-labelledby="fin-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Qui finance, qui est accompagné</span>
      <h2 id="fin-title">L'entreprise finance. La personne est accompagnée.</h2>
    </div>
    <div class="grid grid-3">
      <div class="card"><span class="tag tag-neutral">Client et sponsor</span><h3>L'entreprise</h3><p>Elle pose la question à traiter, valide le cadre et reçoit uniquement la synthèse convenue au démarrage.</p></div>
      <div class="card"><span class="tag tag-cap">Bénéficiaire directe</span><h3>La personne</h3><p>Elle dispose d'un espace confidentiel. Elle n'est ni évaluée ni surveillée.</p></div>
      <div class="card"><span class="tag tag-neutral">Tiers externe</span><h3>CAP Bascule</h3><p>Nous tenons le cadre écrit, les entretiens et la préparation des conversations.</p></div>
    </div>
    <p class="note">L'entreprise ne délègue pas sa responsabilité managériale. Elle se donne un cadre pour l'exercer.</p>
  </div>
</section>

<section class="section" id="confidentialite" aria-labelledby="conf-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Confidentialité et limites</span>
      <h2 id="conf-title">Un espace confidentiel, pas un dispositif de surveillance</h2>
    </div>
    <div class="two-col">
      <div>
        <h3 class="mt-0" style="margin-bottom:12px">Ce qui reste entre la personne et nous</h3>
        <ul class="checklist cap">
          <li>Aucun verbatim n'est transmis.</li>
          <li>Aucun compte rendu individuel n'est envoyé automatiquement.</li>
          <li>La personne n'est pas évaluée.</li>
        </ul>
      </div>
      <div>
        <h3 class="mt-0" style="margin-bottom:12px">Ce qui est défini avant le démarrage</h3>
        <ul class="checklist cap">
          <li>Les règles de remontée d'information.</li>
          <li>Les destinataires d'une éventuelle synthèse.</li>
          <li>Les situations pouvant donner lieu à une alerte.</li>
        </ul>
      </div>
    </div>
    {PRINCIPLES}
    {ISNOT}
  </div>
</section>

<section class="section alt" aria-labelledby="nous-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Qui accompagne</span>
      <h2 id="nous-title">Nous connaissons les deux côtés de la relation</h2>
      <p class="lead">Notre expérience vient du recrutement IT, des ESN et des environnements tech. Nous avons vu des recrutements réussis sur le papier se défaire, des managers sans bande passante et des départs mal préparés.</p>
    </div>
    <div class="people">
      {person_shirley()}
      {PERSON_CORALIE}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="cfaq-title">
  <div class="wrap narrow">
    <div class="section-head"><span class="kicker">Questions fréquentes</span><h2 id="cfaq-title">Ce que l'on nous demande souvent</h2></div>
    <div class="faq">
      <details><summary>Qui paie l'accompagnement&nbsp;?</summary><p>L'entreprise, au forfait. Le périmètre et le prix sont définis avant le démarrage.</p></details>
      <details><summary>Est-ce que l'entreprise reçoit ce que la personne dit&nbsp;?</summary><p>Non. Aucun verbatim ni compte rendu individuel n'est transmis automatiquement. Seule une synthèse limitée aux éléments convenus au démarrage est partagée, avec les destinataires définis à l'avance.</p></details>
      <details><summary>Est-ce du coaching ou de la thérapie&nbsp;?</summary><p>Ni l'un ni l'autre. Ce n'est pas une thérapie ni un accompagnement médical, et ce n'est pas du coaching&nbsp;: c'est un accompagnement concret, centré sur une situation et une décision, avec un début et une fin.</p></details>
      <details><summary>Que se passe-t-il si la personne veut partir&nbsp;?</summary><p>C'est une option légitime. Nous l'aidons à préparer les conversations nécessaires et une sortie propre, dans le cadre convenu.</p></details>
      <details><summary>Et si l'entreprise souhaite qu'elle reste&nbsp;?</summary><p>Nous pouvons éclairer les conditions d'un maintien, mais nous ne cherchons pas à convaincre la personne. Chacun reste maître de sa décision.</p></details>
      <details><summary>Que se passe-t-il si la situation relève du juridique ou du médical&nbsp;?</summary><p>Nous le disons clairement et orientons vers les professionnels compétents. Nous ne nous substituons ni à un avocat ni à un médecin.</p></details>
      <details><summary>Peut-on accompagner une personne qui a déjà quitté l'entreprise&nbsp;?</summary><p>Oui, si l'entreprise finance l'accompagnement dans le cadre de la séparation. C'est l'objet de CAP Rebond.</p></details>
    </div>
  </div>
</section>

{cta_band("Une situation professionnelle est en train de basculer&nbsp;?", "Échangeons 30 minutes. Décrivez-nous la situation, sans détail médical ni nominatif&nbsp;: nous vous dirons honnêtement si un accompagnement est pertinent.", ("Parler d'une situation sensible", "/contact.html?besoin=situation"), cap=True)}
</main>"""

# =====================================================================
# CAS CLIENTS
# =====================================================================
cases_body = f"""<main id="main">
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Cas clients</span>
    <h1>Des équipes tech construites, <em>poste après poste.</em></h1>
    <p class="lead">Six missions BUILD RH, racontées par le problème à résoudre&nbsp;: le contexte, le besoin, l'intervention et le résultat.</p>
  </div>
</section>

<section class="section" aria-labelledby="liste-title">
  <div class="wrap">
    <h2 id="liste-title" class="sr-only">Les six missions</h2>
    {cases_grid()}
    <p class="note">Les cas CAP Bascule sont présentés de façon anonymisée. <span class="todo">Cas anonymisés CAP Bascule à ajouter</span></p>
  </div>
</section>

<section class="section alt" aria-labelledby="reco-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Recommandations LinkedIn</span>
      <h2 id="reco-title">Ce qu'en disent celles et ceux qui ont travaillé avec Shirley</h2>
    </div>
    {quotes(4, all_layout=True)}
    <div class="section-foot"><a class="link-arrow build" href="/a-propos.html#recommandations">Toutes les recommandations <span aria-hidden="true">→</span></a></div>
  </div>
</section>

{cta_band("Votre situation ressemble à l'une de celles-ci&nbsp;?", "Parlons du contexte, du besoin et du calendrier. Vous saurez rapidement quelle formule a du sens.", ("Parler d'un recrutement", "/contact.html?besoin=recrutement"), ("Parler d'une situation sensible", "/contact.html?besoin=situation"))}
</main>"""

# =====================================================================
# À PROPOS
# =====================================================================
POSTS = [
    ("ia-le-vrai-changement-ne-se-joue-pas-seulement-dans-le-code-mais-dans-lorganisation-du-travail/", "9.jpeg", "« IA : le vrai changement ne se joue pas seulement dans le code, mais dans l'organisation du travail »", "12 nov. 2026"),
    ("je-ne-suis-pas-desorganisee-mon-cerveau-ne-fonctionne-pas-en-ligne-droite/", "10.jpeg", "« Je ne suis pas désorganisée : mon cerveau ne fonctionne pas en ligne droite »", "10 nov. 2026"),
    ("quand-voir-les-problemes-devient-un-probleme-au-travail/", "11.jpg", "« Quand voir les problèmes devient un problème au travail »", "6 nov. 2026"),
    ("ia-et-developpement-pour-olivier-nouguier-lenjeu-est-de-garder-le-controle/", "1.jpg", "IA et développement : pour Olivier Nouguier, l'enjeu est de garder le contrôle", "1 sept. 2026"),
    ("ia-generative-en-entreprise-ce-nest-pas-juste-un-outil-en-plus-cest-un-seisme-culturel-temoignage-de-jerome-duchemin-dsi-dacs/", "2.jpg", "« IA générative en entreprise : ce n'est pas juste un outil en plus » — Jérôme Duchemin, DSI d'ACS", "24 août 2026"),
    ("repenser-la-valeur-les-metiers-et-lorganisation-a-lere-de-lia-entretien-avec-mathilde-rigabert-ctpo/", "3.jpg", "Repenser la valeur, les métiers et l'organisation à l'ère de l'IA — Mathilde Rigabert (CTPO)", "18 août 2026"),
    ("un-an-pour-faire-basculer-plus-de-300-ingenieurs-vers-lia-il-etait-une-fois-le-temoignage-de-nicolas-martignole-back-market/", "4.jpg", "Un an pour faire basculer plus de 300 ingénieurs vers l'IA — Nicolas Martignole (Back Market)", "24 juil. 2026"),
    ("ton-code-nest-pas-toi-mais-bientot-ce-sera-toujours-toi-qui-paiera-quand-lia-se-trompe/", "5.jpg", "Ton code n'est pas toi (mais bientôt, ce sera toujours toi) — qui paiera quand l'IA se trompe ?", "22 juil. 2026"),
    ("sur-une-journee-type-je-code-peut-etre-10-du-temps-quelle-realite-derriere-le-mot-ia-interview-de-cedric-locchi/", "6.jpg", "« Sur une journée type, je code peut-être 10 % du temps » — Cédric Locchi", "21 juil. 2026"),
    ("on-est-passes-de-driven-by-ai-a-ai-first-puis-a-ai-only-plongee-dans-la-transformation-ia-de-sfeir/", "7.webp", "« On est passés de driven by AI à AI first, puis à AI only » — la transformation IA de SFEIR", "13 juil. 2026"),
    ("le-loup-et-le-chien/", "8.jpg", "Le Loup et le chien", "9 juil. 2026"),
]
posts_html = '<div class="posts">\n' + "\n".join(
    f'<a class="post" href="https://prompt-humain.ghost.io/{u}" rel="noopener"><img src="/assets/blog/{img}" alt="" loading="lazy" decoding="async"><span class="meta"><span class="t">{t}</span><span class="d">{d}</span></span></a>'
    for u, img, t, d in POSTS[:8]) + "\n</div>"
posts_home = '<div class="posts">\n' + "\n".join(
    f'<a class="post" href="https://prompt-humain.ghost.io/{u}" rel="noopener"><img src="/assets/blog/{img}" alt="" loading="lazy" decoding="async"><span class="meta"><span class="t">{t}</span><span class="d">{d}</span></span></a>'
    for u, img, t, d in POSTS[:4]) + "\n</div>"
index_body = index_body.replace("__POSTS_HOME__", posts_home)

about_body = f"""<main id="main">
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">À propos</span>
    <h1>Du recrutement à la stratégie des talents, <em>vu des deux côtés de la table.</em></h1>
    <p class="lead">BUILD RH, c'est Shirley Almosni Chiche&nbsp;: 15 ans en recrutement et conseil RH, dont 8 ans en indépendante, aux côtés des dirigeants et des managers comme des candidats. CAP Bascule est co-porté avec Coralie Nohel.</p>
  </div>
</section>

<section class="section" aria-labelledby="shirley-title">
  <div class="wrap two-col">
    <div>
      <div class="person" style="grid-template-columns:1fr">
        <div class="photo" style="width:168px;height:168px"><img src="/assets/shirley-portrait.jpg" alt="Portrait de Shirley Almosni Chiche" width="400" height="400" decoding="async"></div>
      </div>
      <h2 id="shirley-title" class="mt-m" style="font-size:clamp(1.8rem,3.6vw,2.4rem)">Shirley Almosni Chiche</h2>
      <p class="muted mt-s">Consultante en stratégie des talents &amp; transformation du travail<br>Fondatrice de BUILD RH · co-fondatrice de CAP Bascule · Paris</p>
      <div class="facts">
        <div><strong>15 ans</strong><span>en recrutement et conseil RH</span></div>
        <div><strong>8 ans</strong><span>en indépendante</span></div>
        <div><strong>3 livres</strong><span>sur le recrutement IT</span></div>
      </div>
      <div class="cta-row mt-m"><a class="link-arrow" href="{SHIRLEY_LI}" rel="noopener">LinkedIn <span aria-hidden="true">↗</span></a><a class="link-arrow" href="https://github.com/AlmosniShirley" rel="noopener">GitHub <span aria-hidden="true">↗</span></a></div>
    </div>
    <div>
      <p class="lead mt-0" style="color:var(--ink)">J'aide les dirigeants, DRH et managers à transformer leurs enjeux de croissance, d'organisation et de performance en décisions talent concrètes&nbsp;: clarifier les rôles, identifier les compétences critiques, objectiver les situations et suivre les actions décidées.</p>
      <p>J'ai accompagné des environnements tech, mais aussi des organisations confrontées à des enjeux plus larges de structuration, d'attractivité et de transformation. Mon expérience du recrutement tech m'a appris à comprendre rapidement des environnements complexes&nbsp;; j'étends aujourd'hui ce savoir-faire à la stratégie des talents, à la performance managériale et à l'évolution du travail à l'ère de l'IA.</p>
      <p>Ma valeur tient dans le fait de travailler à la fois sur la <strong>stratégie</strong> (ce que l'équipe doit devenir), le <strong>process</strong> (comment on recrute), la <strong>relation</strong> (managers, candidats, équipes) et l'<strong>exécution</strong> (sourcing, entretiens, closing).</p>
      <p>Autrice de <em>Les joies du recruteur</em>, <em>Startuffe Nation</em> et <em>The Pragmatic Recruiter</em>, je suis intervenue à BlendWebMix, Sunny Tech, Devoxx et à la Journée de la Tech.</p>
      <blockquote class="pull-quote" style="font-size:clamp(1.05rem,2vw,1.3rem)">Ma conviction&nbsp;: le recrutement n'est pas une fonction support isolée. C'est un levier de capacité d'exécution.</blockquote>
      <div class="chips mt-m" aria-label="Valeurs"><span class="chip">Empathie</span><span class="chip">Satisfaction</span><span class="chip">Ténacité</span></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="parcours-title">
  <div class="wrap two-col">
    <div>
      <span class="kicker">Parcours</span>
      <h2 id="parcours-title" style="font-size:clamp(1.6rem,3.2vw,2.2rem)">15 ans au plus près des décisions talent</h2>
      <p class="mt-s muted">Début de carrière&nbsp;: conseil RH et recrutement (SOLIC), commercial (SFR Business Team), category management (Pixmania-PRO), marketing à Montréal, produit (General Motors).</p>
    </div>
    <ol class="timeline">
      <li><div><strong>Fondatrice, BUILD RH</strong><span class="muted" style="display:block;font-size:.9rem">depuis 2018</span><p class="mt-0">Conseil auprès de dirigeants, DRH et managers&nbsp;: cadrage des rôles critiques, évaluation, décision et suivi. Missions RPO, dont Sunday&nbsp;: 18 recrutements et 176 entretiens. Co-porteuse de CAP Bascule.</p></div></li>
      <li><div><strong>Responsable Recrutement &amp; Communication RH, Carbon IT</strong><span class="muted" style="display:block;font-size:.9rem">2015 – 2018</span><p class="mt-0">Stratégie de recrutement de bout en bout, contribution à la politique salariale, management de l'équipe recrutement, démarche RSE avec la direction, relations écoles et événements.</p></div></li>
      <li><div><strong>Consultante en recrutement IT, Whymper &amp; Associés puis Skillink</strong><span class="muted" style="display:block;font-size:.9rem">2011 – 2015</span><p class="mt-0">Chasse et conseil pour des cabinets de conseil, banques, assurances et éditeurs, sur le cycle complet.</p></div></li>
    </ol>
  </div>
</section>

<section class="section alt" aria-labelledby="forces-title">
  <div class="wrap">
    <div class="section-head"><span class="kicker">Ce que j'apporte</span><h2 id="forces-title">Quatre forces, au service de vos équipes</h2></div>
    <div class="grid grid-4">
      <div class="card"><h3>Une forte capacité d'entretiens</h3><p>J'absorbe un volume important de rendez-vous dans des contextes de scale-up où il faut délivrer vite et bien.</p></div>
      <div class="card"><h3>Le matching</h3><p>Expérience, outils d'IA et intelligence émotionnelle combinés pour amener les bonnes personnes dans le process.</p></div>
      <div class="card"><h3>Qualité et expérience candidat</h3><p>Rythme, culture du feedback, annonces détaillées et transparentes&nbsp;: chaque étape du parcours candidat est soignée.</p></div>
      <div class="card"><h3>Conseil et amélioration continue</h3><p>Immersion dans les équipes et audit pour accompagner le changement. Le freelancing comme démarche d'impact.</p></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="ia-title">
  <div class="wrap two-col">
    <div>
      <span class="kicker">Outils</span>
      <h2 id="ia-title" style="font-size:clamp(1.6rem,3.2vw,2.2rem)">L'IA comme levier, pas comme promesse</h2>
    </div>
    <div>
      <p>J'utilise l'IA pour affiner le sourcing, préparer les entretiens et gagner du temps sur ce qui peut l'être. Le jugement, la relation et la décision restent humains.</p>
      <p>Je m'intéresse aussi à la façon dont l'IA transforme le contenu des métiers et les pratiques managériales, sans confondre vitesse de production, qualité du jugement et responsabilité de la décision.</p>
      <div class="chips mt-s"><span class="chip">LinkedIn Recruiter</span><span class="chip">Jarvi</span><span class="chip">Claude</span><span class="chip">Dust</span></div>
      <p class="mt-m muted">Communautés dont je fais partie&nbsp;:</p>
      <div class="chips">
        <a class="chip logo" href="https://takomu.ai/" rel="noopener"><img src="/assets/logos/takomu.svg" alt="" loading="lazy">TAKOMU · IA</a>
        <a class="chip logo" href="https://www.arboriia.tech/" rel="noopener"><img src="/assets/logos/arboriia.svg" alt="Arboriia" loading="lazy" style="height:14px"></a>
      </div>
    </div>
  </div>
</section>

<section class="section cap-zone" aria-labelledby="coralie-title">
  <div class="wrap">
    <div class="section-head"><span class="kicker" style="color:var(--cap)">CAP Bascule</span><h2 id="coralie-title">Co-porté avec Coralie Nohel</h2></div>
    <div class="people" style="grid-template-columns:minmax(0,1fr)">{person_coralie(short=False)}</div>
  </div>
</section>

<section class="section" aria-labelledby="blog-title">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Contenu et prise de parole</span>
      <h2 id="blog-title">Prompt Humain, le blog</h2>
      <p class="lead">Entretiens et réflexions sur l'IA, l'organisation du travail et la neurodiversité.</p>
    </div>
    {posts_html}
    <div class="section-foot cta-row"><a class="link-arrow build" href="https://prompt-humain.ghost.io/" rel="noopener">Tous les articles <span aria-hidden="true">↗</span></a><a class="link-arrow" href="https://github.com/AlmosniShirley" rel="noopener">Projets et expérimentations sur GitHub <span aria-hidden="true">↗</span></a></div>
  </div>
</section>

<section class="section alt" id="recommandations" aria-labelledby="allreco-title">
  <div class="wrap">
    <div class="section-head"><span class="kicker">Recommandations LinkedIn</span><h2 id="allreco-title">Ce qu'en disent collègues et candidats</h2></div>
    {quotes(all_layout=True)}
  </div>
</section>

{cta_band("Travaillons ensemble", "Un rôle à clarifier, un recrutement à lancer ou une situation à démêler&nbsp;: choisissez votre porte d'entrée.", ("Parler d'un recrutement", "/contact.html?besoin=recrutement"), ("Parler d'une situation sensible", "/contact.html?besoin=situation"))}
</main>"""

# =====================================================================
# CONTACT
# =====================================================================
contact_body = f"""<main id="main">
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Contact</span>
    <h1>Par quoi voulez-vous <em>commencer&nbsp;?</em></h1>
    <p class="lead">Un enjeu de talents à clarifier, un recrutement à lancer, un process à structurer ou une situation professionnelle sensible&nbsp;: quelques lignes suffisent pour démarrer.</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    {CONTACT_ASIDE}
    {contact_form("form-contact")}
  </div>
</section>
<section class="section alt" aria-labelledby="next-title">
  <div class="wrap">
    <div class="section-head"><span class="kicker">Ensuite</span><h2 id="next-title">Ce qui se passe après votre message</h2></div>
    <ol class="method" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">
      <li><strong>Une réponse rapide</strong><p>Shirley répond généralement sous 24&nbsp;h pour proposer un premier échange.</p></li>
      <li><strong>Un premier échange</strong><p>Comprendre le contexte, le besoin et l'urgence. Sans engagement.</p></li>
      <li><strong>Une proposition claire</strong><p>Périmètre, durée et indicateurs, définis ensemble avant tout démarrage.</p></li>
    </ol>
  </div>
</section>
</main>"""

# =====================================================================
# 404
# =====================================================================
nf_body = """<main id="main">
<section class="page-hero" style="border-bottom:none">
  <div class="wrap">
    <span class="eyebrow">Erreur 404</span>
    <h1>Cette page n'existe pas <em>ou a changé d'adresse.</em></h1>
    <p class="lead">Le site BUILD RH a été réorganisé. Voici les principaux points d'entrée.</p>
    <div class="cta-row">
      <a class="btn btn-build" href="/build-rh.html">Recruter sans ralentir</a>
      <a class="btn btn-cap" href="/cap-bascule.html">Gérer une situation sensible</a>
      <a class="btn btn-outline" href="/">Retour à l'accueil</a>
    </div>
  </div>
</section>
</main>"""

PAGES = [
    ("index", "Stratégie des talents, recrutement &amp; transitions professionnelles | BUILD RH",
     "BUILD RH aide dirigeants, DRH et managers à transformer leurs enjeux de croissance en décisions talent concrètes : de la stratégie au recrutement, et transitions sensibles avec CAP Bascule.",
     index_body, ld(ORG), "", False),
    ("build-rh", "De la stratégie au recrutement : la méthode | BUILD RH",
     "La méthode BUILD RH en cinq temps : Stratégie, Capacités, Rôles, Recrutement et Ancrage. Une vision stratégique en amont, dans l'organisation, jusqu'au recrutement des bonnes personnes.",
     build_body, crumbs("La méthode", "/build-rh.html"), "", False),
    ("cap-bascule", "CAP Bascule, transitions professionnelles sensibles | BUILD RH",
     "CAP Bascule : un accompagnement externe et confidentiel, financé par l'entreprise, pour clarifier une situation professionnelle sensible, décider et traverser la transition.",
     cap_body, crumbs("CAP Bascule", "/cap-bascule.html"), "theme-cap", False),
    ("cas-clients", "Cas clients recrutement tech : Sunday, Pix, DeepReach | BUILD RH",
     "Sunday, Pix, DeepReach, Elax Énergie, Ilek, Moments Lab : contexte, besoin, intervention et résultat de six missions de recrutement tech BUILD RH.",
     cases_body, crumbs("Cas clients", "/cas-clients.html"), "", False),
    ("a-propos", "Shirley Almosni Chiche, stratégie des talents | BUILD RH",
     "Consultante en stratégie des talents et transformation du travail : 15 ans en recrutement et conseil RH, dont 8 ans en indépendante. CAP Bascule co-porté avec Coralie Nohel.",
     about_body, crumbs("À propos", "/a-propos.html") + ld({"@context": "https://schema.org", "@type": "Person", "name": "Shirley Almosni Chiche",
        "jobTitle": "Consultante en stratégie des talents et transformation du travail, fondatrice de BUILD RH", "worksFor": {"@id": SITE + "/#org"}, "image": SITE + "/assets/shirley-portrait.jpg",
        "url": SITE + "/a-propos.html", "address": {"@type": "PostalAddress", "addressLocality": "Paris", "addressCountry": "FR"},
        "knowsAbout": ["Stratégie des talents", "Performance managériale", "Évolution des compétences", "Recrutement tech", "RPO", "Process de recrutement", "Neurodiversité au travail", "IA et recrutement"],
        "sameAs": [SHIRLEY_LI, "https://github.com/AlmosniShirley", "https://prompt-humain.ghost.io/", "https://www.youtube.com/@TDArHH"]}), "", False),
    ("contact", "Contact : recrutement ou situation sensible | BUILD RH",
     "Un besoin de recrutement, de structuration ou une situation professionnelle sensible ? Décrivez votre contexte en quelques lignes.",
     contact_body, crumbs("Contact", "/contact.html"), "", False),
    ("rpo-recrutement-tech", "RPO recrutement tech : externaliser sans perdre la main | BUILD RH",
     "Qu'est-ce qu'un RPO (Recruitment Process Outsourcing) ? Différences avec un cabinet, quand l'utiliser, et comment partir de la stratégie pour en faire une capacité durable.",
     G_RPO, crumbs("Guides", "/rpo-recrutement-tech.html") + ld({"@context": "https://schema.org", "@type": "Article", "headline": "RPO : externaliser le recrutement tech sans perdre la main", "inLanguage": "fr", "dateModified": "2026-11-16", "author": {"@type": "Person", "name": "Shirley Almosni Chiche", "url": SITE + "/a-propos.html"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + "/rpo-recrutement-tech.html"}), "", False),
    ("recrutement-tech-startup", "Recrutement tech en startup et scale-up à Paris | BUILD RH",
     "Recruter des développeurs, profils data et product en startup ou scale-up : ce qui bloque, la méthode qui fonctionne, et des exemples concrets.",
     G_STARTUP, crumbs("Guides", "/recrutement-tech-startup.html") + ld({"@context": "https://schema.org", "@type": "Article", "headline": "Recruter des profils tech en startup et en scale-up", "inLanguage": "fr", "dateModified": "2026-11-16", "author": {"@type": "Person", "name": "Shirley Almosni Chiche", "url": SITE + "/a-propos.html"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + "/recrutement-tech-startup.html"}), "", False),
    ("recrutement-inclusif-neurodiversite", "Recrutement inclusif et neurodiversité (TDAH) | BUILD RH",
     "TDAH, dyslexie, autisme : ce qui exclut sans le vouloir dans un process de recrutement, et les pratiques concrètes pour recruter des profils neuroatypiques.",
     G_NEURO, crumbs("Guides", "/recrutement-inclusif-neurodiversite.html") + ld({"@context": "https://schema.org", "@type": "Article", "headline": "Recrutement inclusif : ne plus passer à côté des profils neuroatypiques", "inLanguage": "fr", "dateModified": "2026-11-16", "author": {"@type": "Person", "name": "Shirley Almosni Chiche", "url": SITE + "/a-propos.html"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + "/recrutement-inclusif-neurodiversite.html"}), "", False),
    ("404", "Page introuvable | BUILD RH", "Cette page n'existe pas ou a changé d'adresse.", nf_body, "", "", True),
]

import html as _html, re as _re
def faq_ld(body):
    qa = _re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", body, _re.S)
    if not qa: return ""
    clean = lambda x: _html.unescape(_re.sub(r"<[^>]+>", "", x)).replace("\u00a0", " ").strip()
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(r)}} for q, r in qa]})

for name, title, desc, body, jsonld, cls, noindex in PAGES:
    jsonld = jsonld + faq_ld(body)
    html = page(name, title, desc, body, current=name, jsonld=jsonld, body_class=cls, noindex=noindex)
    with open(os.path.join(OUT, f"{name}.html"), "w") as f:
        f.write(html)
    print("wrote", name)

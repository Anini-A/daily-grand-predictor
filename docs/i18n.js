const TRANSLATIONS = {
  en: {
    page_title: "Daily Grand Predictor",
    header_updated: "auto-updated after every draw",

    h_ai_next_pick: "🎯 Next pick",
    h_lucky_numbers: "🍀 Your lucky numbers",
    h_how_ai_predicts: "🎲 How the pick is made",
    h_forever_pick: "🔒 AI's forever pick",
    h_hot_cold: "🔥 Hot &amp; cold numbers",
    h_hot_pairs: "🤝 Hot pairs",
    h_honest_scorecard: "📊 Honest scorecard",
    h_chart_title: "Picks vs. random baseline, per draw",
    h_history_title: "Draw history",

    explainer_p1: `Each pick is a lucky dip that leans towards <strong>hot numbers</strong>.
        The more often a number came up in the <strong>last 50 draws</strong>, the
        better its chance of being picked. Every number can still come up, and the
        Grand Number is picked the same way. The draw date sets the dip, so each
        draw gets its own pick.`,
    explainer_p2: `Daily Grand is a fair, independent draw, so leaning towards hot
        numbers doesn't improve the odds. We replayed 865 past draws and no method
        did better than luck. Consider this a fun extra, not a strategy.`,
    why_change_q: "Why are the older predictions almost all the same?",
    why_change_a: `They came from a machine-learning model trained to keep its
        <strong>error</strong> as small as possible. A fair lottery has no pattern to
        learn, so its safest guess was simply the <em>average draw</em>, roughly
        <strong>8, 17, 25, 33 and 42</strong>, and its picks barely moved. The
        hot-number picks replaced it so that each draw gets a fresh set. The
        scorecard below keeps the two apart.`,
    pairs_hint: "Number pairs that have landed together in the same draw most often.",
    legend_model_hits: "Pick hits",
    legend_random_baseline: "Random baseline",
    th_date: "Date",
    th_drawn: "Drawn",
    th_predicted: "Predicted",
    th_hits: "Hits",
    th_grand: "Grand",
    footer: "Data scraped from LotteryExtreme &middot; regenerated automatically after each draw",

    lucky_title_number: "Your lucky number",
    lucky_sub_number: "Drawn in {pct}% of all {n} draws &mdash; more than any other number.",
    lucky_title_grand: "Your lucky Grand Number",
    lucky_sub_grand: "Drawn in {pct}% of all {n} draws.",

    hotcold_hint: "Based on all {n} draws on record. Hot = drawn more often than average, cold = less.",
    pairs_together: "together {n}&times;",

    forever_analysis: "Built from the 5 main numbers with the strongest historical showing ({numbers}, each appearing {min}-{max} times across {n} draws) plus the most frequent Grand Number ({grand}). Daily Grand is a fair, independent draw, so this doesn't predict anything - but if you're committing to one combination forever, anchoring to historical frequency is at least a reasoned starting point rather than a totally arbitrary one.",

    hero_label: "Next predicted draw &mdash; {date}",
    hero_generated: "Generated {datetime}",
    hero_disclaimer: "Daily Grand is a fair, independent draw. This pick is for fun &mdash; see the honest scorecard below for how the picks actually perform.",
    hero_empty: "No prediction available yet.",

    kpi_draws_audited: "Draws audited",
    kpi_model_avg: "Average matches",
    kpi_chance_of: "chance: {v}/5",
    kpi_edge: "Edge over chance",
    kpi_z: "z = {v}",
    kpi_grand_hits: "Grand Number hits",
    kpi_chance: "chance: {v}",
    method_hot: "🔥 Hot-number picks (current)",
    method_ensemble: "🤖 Machine-learning model (retired)",
    method_empty: "No draws scored yet. Results appear after the first draw with a hot-number pick.",
    kpi_empty: "Not enough history to audit yet.",

    verdict_early: "Too early to judge: one good or bad draw still swings this score a lot. The verdict appears after 30 scored draws.",
    verdict_chance: "<strong>z = {z}</strong> &mdash; in plain terms, these picks are scoring right in line with random guessing. Picture this number as a needle: <strong>0 is pure luck</strong>, and it would have to reach <strong>2</strong> to signal any real skill. At {z} it's nowhere close &mdash; exactly what you'd expect from a fair lottery.",
    verdict_above: "<strong>z = {z}</strong> &mdash; these picks scored a little above random over this stretch, but with so few draws that's just a lucky run (it happens roughly 1 time in 40) and will drift back toward pure chance.",
    verdict_below: "<strong>z = {z}</strong> &mdash; these picks scored a little below random over this stretch. That's also just luck &mdash; for random picks an unlucky run is exactly as likely as a lucky one.",

    chart_empty: "No draws to chart yet.",
    chart_tooltip: "Pick: {hits}/5 &middot; Random avg: {baseline}/5",
    history_empty: "No draws to show yet.",
    grand_hit: "🎯 Hit",
    grand_tip: "Predicted {pred}, drawn {act}",
    loading: "Loading&hellip;",
  },
  fr: {
    page_title: "Daily Grand Predictor",
    header_updated: "mis à jour après chaque tirage",

    h_ai_next_pick: "🎯 Prochain choix",
    h_lucky_numbers: "🍀 Vos numéros chanceux",
    h_how_ai_predicts: "🎲 Comment le choix est fait",
    h_forever_pick: "🔒 Le choix éternel de l'IA",
    h_hot_cold: "🔥 Numéros chauds et froids",
    h_hot_pairs: "🤝 Paires chaudes",
    h_honest_scorecard: "📊 Bilan honnête",
    h_chart_title: "Choix vs. base aléatoire, par tirage",
    h_history_title: "Historique des tirages",

    explainer_p1: `Chaque choix est une pige au hasard qui penche vers les
        <strong>numéros chauds</strong>. Plus un numéro est sorti souvent dans les
        <strong>50 derniers tirages</strong>, plus il a de chances d'être choisi.
        Tous les numéros peuvent quand même sortir, et le numéro Grand est choisi de
        la même façon. La date du tirage détermine la pige, donc chaque tirage a son
        propre choix.`,
    explainer_p2: `Daily Grand est un tirage équitable et indépendant, donc pencher
        vers les numéros chauds n'améliore pas les chances. Nous avons rejoué 865
        tirages passés et aucune méthode n'a fait mieux que le hasard. Considérez ceci
        comme un supplément amusant, pas une stratégie.`,
    why_change_q: "Pourquoi les anciennes prédictions sont-elles presque toutes pareilles ?",
    why_change_a: `Elles venaient d'un modèle d'apprentissage automatique entraîné à
        garder son <strong>erreur</strong> la plus petite possible. Une loterie
        équitable n'a aucun schéma à apprendre, donc sa supposition la plus sûre était
        simplement le <em>tirage moyen</em>, environ <strong>8, 17, 25, 33 et
        42</strong>, et ses choix bougeaient à peine. Les choix de numéros chauds
        l'ont remplacé pour que chaque tirage ait une nouvelle combinaison. Le bilan
        ci-dessous sépare les deux.`,
    pairs_hint: "Paires de numéros sorties ensemble le plus souvent dans le même tirage.",
    legend_model_hits: "Coups du choix",
    legend_random_baseline: "Base aléatoire",
    th_date: "Date",
    th_drawn: "Tirés",
    th_predicted: "Prédits",
    th_hits: "Coups",
    th_grand: "Grand",
    footer: "Données extraites de LotteryExtreme &middot; régénérées automatiquement après chaque tirage",

    lucky_title_number: "Votre numéro chanceux",
    lucky_sub_number: "Tiré dans {pct}% des {n} tirages &mdash; plus que tout autre numéro.",
    lucky_title_grand: "Votre numéro Grand chanceux",
    lucky_sub_grand: "Tiré dans {pct}% des {n} tirages.",

    hotcold_hint: "Basé sur les {n} tirages enregistrés. Chaud = tiré plus souvent que la moyenne, froid = moins souvent.",
    pairs_together: "ensemble {n}&times;",

    forever_analysis: "Construit à partir des 5 numéros principaux les plus fréquents historiquement ({numbers}, chacun apparu {min} à {max} fois sur {n} tirages) plus le numéro Grand le plus fréquent ({grand}). Daily Grand est un tirage équitable et indépendant, donc cela ne prédit rien - mais si vous devez miser sur une seule combinaison pour toujours, s'appuyer sur la fréquence historique est un point de départ plus réfléchi qu'un choix totalement arbitraire.",

    hero_label: "Prochain tirage prédit &mdash; {date}",
    hero_generated: "Généré le {datetime}",
    hero_disclaimer: "Daily Grand est un tirage équitable et indépendant. Ce choix est pour le plaisir &mdash; consultez le bilan honnête ci-dessous pour voir les vrais résultats des choix.",
    hero_empty: "Aucune prédiction disponible pour le moment.",

    kpi_draws_audited: "Tirages analysés",
    kpi_model_avg: "Moyenne de coups",
    kpi_chance_of: "hasard : {v}/5",
    kpi_edge: "Avantage sur le hasard",
    kpi_z: "z = {v}",
    kpi_grand_hits: "Coups du numéro Grand",
    kpi_chance: "hasard : {v}",
    method_hot: "🔥 Choix de numéros chauds (actuel)",
    method_ensemble: "🤖 Modèle d'apprentissage automatique (retiré)",
    method_empty: "Aucun tirage évalué pour le moment. Les résultats apparaîtront après le premier tirage avec un choix de numéros chauds.",
    kpi_empty: "Pas encore assez d'historique pour analyser.",

    verdict_early: "Trop tôt pour juger : un seul bon ou mauvais tirage change encore beaucoup ce résultat. Le verdict apparaîtra après 30 tirages évalués.",
    verdict_chance: "<strong>z = {z}</strong> &mdash; en clair, ces choix obtiennent le même résultat que des choix au hasard. Voyez ce chiffre comme une aiguille : <strong>0 = pur hasard</strong>, et il faudrait atteindre <strong>2</strong> pour indiquer une réelle compétence. À {z}, on en est loin &mdash; précisément ce qu'on attend d'une loterie équitable.",
    verdict_above: "<strong>z = {z}</strong> &mdash; ces choix ont fait un peu mieux que le hasard sur cette période, mais avec aussi peu de tirages ce n'est qu'un coup de chance (environ 1 fois sur 40) qui reviendra vers le pur hasard.",
    verdict_below: "<strong>z = {z}</strong> &mdash; ces choix ont fait un peu moins bien que le hasard sur cette période. C'est aussi juste de la chance &mdash; pour des choix aléatoires, une mauvaise passe est aussi probable qu'une bonne.",

    chart_empty: "Aucun tirage à afficher pour le moment.",
    chart_tooltip: "Choix : {hits}/5 &middot; Moyenne aléatoire : {baseline}/5",
    history_empty: "Aucun tirage à afficher pour le moment.",
    grand_hit: "🎯 Réussi",
    grand_tip: "Prédit {pred}, tiré {act}",
    loading: "Chargement&hellip;",
  },
};

function t(lang, key, vars) {
  const dict = TRANSLATIONS[lang] || TRANSLATIONS.en;
  let str = dict[key] ?? TRANSLATIONS.en[key] ?? key;
  if (vars) {
    for (const [k, v] of Object.entries(vars)) {
      str = str.replaceAll(`{${k}}`, v);
    }
  }
  return str;
}

function getLang() {
  const stored = localStorage.getItem("dg_lang");
  if (stored === "en" || stored === "fr") return stored;
  return navigator.language && navigator.language.toLowerCase().startsWith("fr") ? "fr" : "en";
}

function setLang(lang) {
  localStorage.setItem("dg_lang", lang);
}

function localeFor(lang) {
  return lang === "fr" ? "fr-FR" : "en-US";
}

function applyStaticTranslations(lang) {
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    el.innerHTML = t(lang, el.getAttribute("data-i18n"));
  });
  document.title = t(lang, "page_title");
  document.documentElement.lang = lang;
  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.lang === lang);
  });
}

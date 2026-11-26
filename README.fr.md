# Maurice : l'histoire du droit dans git

[English](README.md)

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="Le droit mauricien dans ce dépôt : ce qu'il contient, les modifications par année d'entrée en vigueur, l'exhaustivité au regard des sources officielles et l'exactitude de ce qui y figure" src="data/effort-light.svg" width="880">
</picture>

Le droit de Maurice sous la forme d'un historique git : un fichier par article ou section, un commit par modification au jour de son entrée en vigueur, et le texte qui a fait chaque modification comme auteur du commit. `git blame` nomme la loi à l'origine de chaque paragraphe ; `git log` liste toutes les modifications d'une section ; une date donne le texte en vigueur ce jour-là.

Ce dépôt fait partie de [lexifina/global-law](https://github.com/lexifina/global-law), un historique git unique pour le droit de chaque pays : c'est le droit national mauricien, que global-law lit sous `mauritius/national/acts/`.

**Ce qu'il contient aujourd'hui :** la Constitution de Maurice (GN 54 de 1968), en 4 versions de 2011 à 2016 ; les codes et lois des Revised Laws of Mauritius du bureau de l'Attorney General (le Code Civil Mauricien, le Code pénal (Criminal Code), le Code de Commerce, le Code de procédure civile, le Companies Act et les autres, consolidés jusqu'en 2018), dans `acts/` ; et les lois, government notices et proclamations que la base de données législative de la Cour suprême publie telles que parues au Journal officiel (Government Gazette), dans `acts/`, `government-notices/` et `proclamations/`. L'organisation est décrite dans [`STRUCTURE.md`](STRUCTURE.md). La loi n° 10 de 2025, qui abroge l'article 7(2) de la Constitution, n'est pas appliquée (voir plus bas).

Chaque section est un fichier : `constitution/s-015.md` est la section 15 de la Constitution, `acts/2001/15-companies-act/s-001.md` la section 1 du Companies Act 2001, `acts/1808/code-civil-mauricien/art-0001.md` l'article 1 du Code Civil Mauricien. Le texte est dans la langue où l'État le publie (anglais ; français pour les codes), un paragraphe par ligne ; les notes de modification entre crochets de l'éditeur sont retirées.

## Questions sous forme de commandes git

| Question | Commande |
| --- | --- |
| Toutes les modifications de la section 15 de la Constitution | `git log -p --word-diff -- constitution/s-015.md` |
| Quelle loi a écrit chaque ligne de la section 15 ? | `git blame constitution/s-015.md` |
| Toutes les modifications, avec leur date d'entrée en vigueur et leur auteur | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" --grep="^In-force:"` |
| La section 15 telle qu'elle était le 1er janvier 2016 | `python tools/on.py 2016-01-01 constitution 15` |

**Hors de git**, nous hébergeons aussi ce corpus publiquement et gratuitement :

- **[Interroger Claude sur le droit mauricien](https://global-law.lexifina.com/v1/try_claude?country=mauritius)** : ouvre Claude avec une première question prête.
- **[Interroger ChatGPT](https://global-law.lexifina.com/v1/try_chatgpt?country=mauritius)** : la même question dans ChatGPT.
- **[Chercher dans le droit mauricien sur notre site](https://lexifina.com/law?country=mauritius&q=freedom+of+movement)** : une recherche sur « freedom of movement », avec le texte de chaque disposition et ses versions, sans compte.
- **[API REST pour développeurs](https://global-law.lexifina.com/v1/search_law?query=freedom+of+movement&jurisdiction=mauritius)** : la même recherche en JSON, sans clé. Voir la [documentation](https://lexifina.com/api/global-law).

Les deux assistants lisent le corpus par le connecteur gratuit Global law (MCP, `https://global-law.lexifina.com/mcp`) ; la première fois, la conversation donne le lien qui l'ajoute.

**L'héberger soi-même, simplement.** Il suffit de git et de Python, et les outils tournent sur votre machine :

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add mauritius/national/acts
python3 tools/law.py show 2026-01-01 mauritius/national/acts/constitution/s-015.md
```

Ouvert dans Claude Code, Cursor, VS Code ou Codex, le clone démarre aussi un serveur MCP local avec les mêmes outils ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## Dates

Chaque commit est daté à midi, heure de Maurice, le jour où la modification a pris effet, et porte cette date dans sa ligne `In-force:` :

- pour une loi modificative de la Constitution, la « Date in force » de l'Assemblée nationale, ou l'article d'entrée en vigueur de la loi ; pour les quatre lois ici, le jour de leur publication au Journal officiel (Constitution, art. 46(4) : aucune loi n'entre en vigueur avant sa publication au Journal officiel, sauf report ou rétroactivité décidés par le Parlement) ;
- pour la plus ancienne version de la Constitution, le 12 décembre 2011, jour d'effet de la loi n° 35 de 2011, dernière modification que la consolidation de l'Attorney General mentionne ;
- pour `acts/`, `government-notices/` et `proclamations/` : la date de la Government Gazette imprimée sur le texte, ou, pour une consolidation des Revised Laws, la dernière date « w.e.f. » (avec effet au) que ses notes indiquent (voir [`STRUCTURE.md`](STRUCTURE.md)).

Chaque modification est attribuée au texte qui la fait (`Act No. 28 of 2016 <act-2016-28@attorneygeneral.invalid>`) ; une consolidation est attribuée à son éditeur, le bureau de l'Attorney General.

## Vérifications

- `tools/check_repo.py` relit chaque version de la Constitution dans git au jour de son entrée en vigueur et la veille, et la compare au corpus : 4 versions, 0 écart ; aucun commit de fusion ni daté dans le futur.
- La plus ancienne version de la Constitution est le PDF de l'Attorney General lu par sa couche texte et comparé caractère par caractère à une seconde extraction indépendante.
- Les versions suivantes sont rejouées par programme à partir des lois publiées : chaque mot inséré figure dans la loi, à l'endroit qu'elle indique.
- [vulnerabilities/](vulnerabilities/) : erreurs de rédaction possibles, repérées par les détecteurs de global-law et vérifiées à la main. Pas encore lancé.

## Ce qu'il ne montre pas

- **La loi n° 10 de 2025.** Elle abroge l'article 7(2), mais entre en vigueur à une date fixée par proclamation, qui n'a pas été trouvée ; elle n'est pas appliquée.
- **L'historique de la Constitution avant le 12 décembre 2011.** La Constitution de 1968 et ses modifications jusqu'en 2011 ne sont pas en ligne sous forme de textes datés.
- **Les autres textes.** Les Revised Laws sont des textes consolidés, une version chacun (datée de la dernière modification que leurs notes indiquent), pas toutes les versions passées ; les lois, government notices et proclamations antérieures à 2024 ne sont accessibles qu'avec un compte sur la base de la Cour suprême et ne figurent pas ici ; la jurisprudence n'est pas dans ce dépôt.

## Sources

| Source | Nature | Versions passées | Remarques |
| --- | --- | --- | --- |
| [Laws of Mauritius](https://attorneygeneral.govmu.org/) (bureau de l'Attorney General) | Revised Laws of Mauritius, un PDF par loi | non, le texte consolidé seulement | Le bureau désigne les Revised Laws LexisNexis de 2016, avec leurs suppléments, comme texte faisant foi |
| [Acts as passed and gazetted](https://mauritiusassembly.govmu.org/mauritiusassembly/index.php/acts-2/) (Assemblée nationale) | Lois telles que publiées au Journal officiel, 2010 à 2026 | telles que publiées | Les lois modificatives de la Constitution |
| [Cour suprême de Maurice, législation](https://supremecourt.govmu.org/legislations) | Lois, government notices (règlements, règles, arrêtés) et proclamations telles que publiées | telles que publiées | Publiques à partir de 2024 ; les fichiers plus anciens exigent un compte et ne sont pas repris |
| [Internet Archive](https://web.archive.org/) | Captures du site de l'Attorney General | le PDF de la Constitution du 21 décembre 2015 | Confirme la plus ancienne version |

## Licence

Voir [`LICENSE`](LICENSE). Les textes sont des publications officielles du gouvernement de Maurice, reproduites avec l'attribution du bureau de l'Attorney General et de la Cour suprême et selon leurs conditions (la Cour suprême autorise la reproduction gratuite, exacte et avec indication de la source) ; l'historique, les messages de commit, les tableaux et les outils sont sous CC0 1.0.

Aucun modèle d'IA n'a écrit, traduit ou corrigé de texte juridique ; les scripts qui lisent les sources et construisent ce dépôt ont été écrits par un modèle d'IA (voir [`REPRODUCE.md`](REPRODUCE.md)).

## Visualisations

- [visualisations/](visualisations/) : graphiques tirés de ce dépôt. Pas encore dessinés.

## Pour aller plus loin

Voir [lexifina/global-law](https://github.com/lexifina/global-law) : [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md), [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md), [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md), [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md).

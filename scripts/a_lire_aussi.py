#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bloc « À lire aussi » en bas de chaque article du blog (maillage interne).

Relançable sans risque : le bloc est remplacé entre ses deux repères.
- LIENS : 3 articles proches, choisis à la main.
- Article absent de LIENS (nouvel article) : les 3 plus récents de sa rubrique,
  et ces 3 articles renvoient vers lui (un seul lien de plus chacun, le plus récent).
Lancé automatiquement par scripts/nouvel-article.py.
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEBUT, FIN = '<!-- a-lire-aussi:debut -->', '<!-- a-lire-aussi:fin -->'
RETOUR = '    <div style="margin-top:48px;padding-top:24px;border-top:1px solid #e3e7ef;"><p><a href="/blog">'
EXCLUS = {'recrutement-auditeur-cac-agde'}

LIENS = {
 'fin-regime-simplifie-tva-2027': ['facturation-electronique-2026', 'calendrier-fiscal-entreprise', 'tva-vehicules-tourisme'],
 'integration-fiscale': ['holding-pour-quoi-faire', 'optimisation-remuneration-dirigeant', 'calendrier-fiscal-entreprise'],
 'tva-vehicules-tourisme': ['fin-regime-simplifie-tva-2027', 'frais-de-repas-2026', 'das2-seuil-2400'],
 'fin-reduction-impot-frais-comptabilite': ['expert-comptable-obligatoire', 'comptabilite-outil-pilotage', 'frais-de-repas-2026'],
 'calendrier-fiscal-entreprise': ['fin-regime-simplifie-tva-2027', 'das2-seuil-2400', 'integration-fiscale'],
 'das2-seuil-2400': ['calendrier-fiscal-entreprise', 'facturation-electronique-2026', 'fin-reduction-impot-frais-comptabilite'],
 'holding-pour-quoi-faire': ['integration-fiscale', 'optimisation-remuneration-dirigeant', 'sarl-ou-sas'],
 'frais-de-repas-2026': ['tva-vehicules-tourisme', 'sport-en-entreprise-exoneration', 'conjoint-collaborateur'],
 'optimisation-remuneration-dirigeant': ['holding-pour-quoi-faire', 'pass-2026', 'csg-capital-2026'],
 'prime-partage-valeur-2026': ['partage-de-la-valeur', 'revalorisation-smic-2026', 'sport-en-entreprise-exoneration'],
 'pass-2026': ['revalorisation-smic-2026', 'salaire-brut-net', 'optimisation-remuneration-dirigeant'],
 'sport-en-entreprise-exoneration': ['cse-anciennete-asc', 'prime-partage-valeur-2026', 'frais-de-repas-2026'],
 'conjoint-collaborateur': ['sarl-ou-sas', 'pass-2026', 'optimisation-remuneration-dirigeant'],
 'partage-de-la-valeur': ['prime-partage-valeur-2026', 'seuils-cse-2026', 'salaire-brut-net'],
 'salaire-brut-net': ['revalorisation-smic-2026', 'pass-2026', 'prime-partage-valeur-2026'],
 'revalorisation-smic-2026': ['salaire-brut-net', 'pass-2026', 'prime-partage-valeur-2026'],
 'code-ape-naf-2025': ['kbis-euid', 'facturation-electronique-2026', 'sarl-ou-sas'],
 'kbis-euid': ['code-ape-naf-2025', 'sarl-ou-sas', 'deposer-le-bilan'],
 'comptabilite-outil-pilotage': ['actif-passif-bilan', 'previsionnel-business-plan', 'expert-comptable-obligatoire'],
 'actif-passif-bilan': ['deposer-le-bilan', 'comptabilite-outil-pilotage', 'previsionnel-business-plan'],
 'deposer-le-bilan': ['actif-passif-bilan', 'comptabilite-outil-pilotage', 'expert-comptable-commissaire-aux-comptes'],
 'sarl-ou-sas': ['previsionnel-business-plan', 'conjoint-collaborateur', 'holding-pour-quoi-faire'],
 'expert-comptable-commissaire-aux-comptes': ['expert-comptable-obligatoire', 'actif-passif-bilan', 'seuils-cse-2026'],
 'expert-comptable-obligatoire': ['expert-comptable-commissaire-aux-comptes', 'fin-reduction-impot-frais-comptabilite', 'comptabilite-outil-pilotage'],
 'previsionnel-business-plan': ['sarl-ou-sas', 'expert-comptable-obligatoire', 'code-ape-naf-2025'],
 'facturation-electronique-2026': ['fin-regime-simplifie-tva-2027', 'code-ape-naf-2025', 'kbis-euid'],
 'don-logement-exoneration-2026': ['plus-value-premiere-cession', 'lmnp-regles-cotisations', 'csg-capital-2026'],
 'lmnp-regles-cotisations': ['plus-value-premiere-cession', 'csg-capital-2026', 'don-logement-exoneration-2026'],
 'csg-capital-2026': ['optimisation-remuneration-dirigeant', 'lmnp-regles-cotisations', 'plus-value-premiere-cession'],
 'plus-value-premiere-cession': ['don-logement-exoneration-2026', 'lmnp-regles-cotisations', 'csg-capital-2026'],
 'cse-anciennete-asc': ['seuils-cse-2026', 'sport-en-entreprise-exoneration', 'partage-de-la-valeur'],
 'seuils-cse-2026': ['cse-anciennete-asc', 'partage-de-la-valeur', 'expert-comptable-commissaire-aux-comptes'],
}

def main():
    os.chdir(ROOT)
    idx = open('blog/index.html', encoding='utf-8').read()
    cartes = {}
    for slug, date, rub, titre in re.findall(
            r'href="/blog/([^"]+)" class="cem-card[^"]*" data-date="([^"]*)" data-rubrique="([^"]*)">.*?<h3>(.*?)</h3>', idx, re.S):
        if slug not in EXCLUS:
            cartes[slug] = (date, rub, titre)
    liens = {s: [x for x in LIENS.get(s, []) if x in cartes] for s in cartes}
    # Nouveaux articles, du plus ancien au plus récent : le plus récent garde le 4e lien
    for s in sorted((s for s in cartes if s not in LIENS), key=lambda s: cartes[s][0]):
        autres = sorted((x for x in cartes if x != s), key=lambda x: (cartes[x][1] == cartes[s][1], cartes[x][0]), reverse=True)
        liens[s] = autres[:3]
        for x in liens[s]:
            if s not in liens[x]:
                liens[x] = liens[x][:3] + [s]
    n = 0
    for s, cibles in liens.items():
        p = 'blog/%s.html' % s
        page = open(p, encoding='utf-8').read()
        propre = re.sub(re.escape('    ' + DEBUT) + '.*?' + re.escape(FIN) + r'\n', '', page, flags=re.S)
        if propre.count(RETOUR) != 1:
            print('ATTENTION, repère introuvable :', p); continue
        bloc = ('    %s\n    <nav class="cem-lire-aussi" aria-label="À lire aussi">\n      <h2>À lire aussi</h2>\n      <ul>\n%s      </ul>\n    </nav>\n    %s\n'
                % (DEBUT, ''.join('        <li><a href="/blog/%s">%s</a></li>\n' % (c, cartes[c][2]) for c in cibles), FIN))
        neuf = propre.replace(RETOUR, bloc + RETOUR)
        if neuf != page:
            open(p, 'w', encoding='utf-8').write(neuf); n += 1
    entrants = {s: sum(s in v for v in liens.values()) for s in liens}
    print('À lire aussi : %d articles, %d mis à jour, minimum de liens reçus : %d' % (len(liens), n, min(entrants.values())))
    print('peu reliés :', [s for s, k in entrants.items() if k < 2])

if __name__ == '__main__':
    main()

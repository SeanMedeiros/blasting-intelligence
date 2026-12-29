# Glossary

Terms used in the application and this documentation, with the French term shown when the interface is in
French (Québec terminology).

## Domain terms

| Term | French | Meaning in Blasting Intelligence |
|---|---|---|
| Blast | Sautage | One firing of one drill pattern, followed from planning to closure through eight statuses. |
| Blaster | Boutefeu | Certified person in charge of loading and firing; recorded on the blast. |
| Drill pattern | Patron de forage | Set of holes on a bench, with its approved design and drillhole design file. |
| Bench | Gradin | Working level of the pit where patterns are drilled. |
| Free face | Face libre | Exposed rock face toward which the blast breaks; profiled by 3D scanning. |
| Front row | Première rangée | Row of holes nearest the free face (row 1 in the design file). |
| Face profile | Profil de face | 3D survey of the free face before the blast. |
| Muckpile | Tas abattu | Broken rock after the blast; can be surveyed. |
| Toe deviation | Déviation au pied | Horizontal distance between the planned and measured bottom of a hole. |
| Redrill | Reforage | Hole to be drilled again (collapsed, or far too short). |
| Stemming | Bourrage | Inert material at the top of a loaded hole. Recorded only as a checkpoint of the approved plan; never calculated. |
| PPV | VPP | Peak particle velocity (mm/s), the main ground-vibration measure. |
| Air overpressure | Surpression d'air | Air blast measured at a monitoring station (dB). |
| Monitoring station | Station de surveillance | Fixed location of a seismograph; *receptor* stations protect a structure or neighbour. |
| VOD | VDD | Velocity of detonation of an explosive product (m/s). |
| Product batch | Lot de produit | Production batch of an explosive product, traced through laboratory tests. |
| Non-conformance (NC) | Non-conformité | Record opened automatically when a test fails, closed by a disposition. |
| Disposition | Décision | Decision on a non-conformance: retest, quarantine, reject, or use as is (engineering). |
| CAPA | Action corrective / préventive | Corrective or preventive action with an owner, a due date and closure evidence. |
| QSSE | QSSE | Quality, safety, security and environment. |
| Work order | Ordre de travail | Unit of planned work (blast, survey campaign, laboratory sampling) with its activities. |
| Approved plan reference | Référence du plan approuvé | Identifier of the engineering document a blast is executed from. The document itself stays in the site's document system. |
| External authorization | Autorisation externe | Authorization to fire issued under site procedures, outside the software; recorded by reference, issuer and role. |
| Reference limit | Limite de référence | Specification, tolerance or monitoring reference value entered from an authorized document. |
| Sampling plan | Plan d'échantillonnage | Site template saying which tests each batch and each blast require. |
| Evidence file | Pièce justificative | Photo or document attached to a record; hashed and never deleted. |
| Audit trail | Piste d'audit | Permanent log of every change, with account, time and values. |

## Status values

| Value | French | Where |
|---|---|---|
| Planned · In preparation · Under inspection · Authorized · In progress · Awaiting verification · Completed · Closed | Planifié · En préparation · En inspection · Autorisé · En cours · En attente de vérification · Terminé · Fermé | Blast workflow ([lifecycle](../BLAST_LIFECYCLE.md)) |
| Within tolerance · Out of tolerance · Redrill required · Accepted by engineer · Not measured | Dans la tolérance · Hors tolérance · Reforage requis · Accepté par l'ingénieur · Non mesuré | Drillhole inspection status |
| Open · Partially blocked · Collapsed | Ouverte · Partiellement obstrué · Effondré | Hole condition |
| Accepted · Under review · Rejected · Pending review | Accepté · En révision · Rejeté · En révision | 3D survey quality |
| Pass · Fail · Not evaluated | Conforme · Non conforme · Non évalué | Laboratory result |
| Valid · Questionable · Invalid · No trigger | Valide · Douteuse · Invalide · Non déclenché | Data quality (laboratory, vibration) |
| Compliant · Exceedance · Not evaluated | Conforme · Dépassement · Non évalué | Vibration compliance |
| Retest · Quarantine · Reject · Use as is (engineering) | Reprise d'essai · Quarantaine · Rejet · Utiliser tel quel (ingénierie) | Non-conformance disposition |
| Observation · Hazard · Near miss · Incident · Positive | Observation · Danger · Quasi-accident · Incident · Positive | Safety observation type |
| Low · Medium · High · Critical | Faible · Moyen · Élevé · Critique | Risk level, alert severity |
| Received · Used · Returned | Reçu · Utilisé · Retourné | Blast product inventory movements |
| Yes · No · N/A | Oui · Non · S.O. | Pre-blast checklist answers |
| Data collection → Verification → Analysis → Interpretation → Improvement proposal → Documentation → Completed | Collecte → Vérification → Analyse → Interprétation → Proposition d'amélioration → Documentation → Terminée | Post-blast review stages |
| On target · Near target · Off target · No data | Cible atteinte · Près de la cible · Hors cible · Aucune donnée | KPI status |

## Schedule change causes

Weather · Equipment · Product supply · Client access · Redrill · Waiting for clearance · Wildlife in exclusion
zone · Other — French: Météo · Équipement · Approvisionnement · Accès client · Reforage · Attente d'autorisation ·
Faune dans la zone d'exclusion · Autre.

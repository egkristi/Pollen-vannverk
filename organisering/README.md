# Organisering

> **Utkast.** Dette er et forslag til hvordan vannverket kan organiseres. Det er ikke juridisk rådgivning, og bør gjennomgås av noen med erfaring fra vannlag eller samvirke før det vedtas.

## Hvorfor organisere

- Drikkevannsforskriften krever **én vannverkseier** som har ansvaret og er kontaktpunkt mot Mattilsynet.
- Anlegget er felles (inntak, hovedledning og manifold), men hver husstand har egen ledning. Ansvar og kostnader må være tydelige, også når eiendommer selges.
- Avtaler med grunneiere og tillatelser fra myndighetene bør stå i en juridisk persons navn.

## Alternativer

| Form | Fordeler | Ulemper |
|---|---|---|
| **Samvirkeforetak (SA) – "Pollen vannverk SA"** (anbefalt) | Vanlig form for vannlag. Medlemmene eier sammen, og ingen hefter personlig. Egen org.nr. Inn- og utmelding er enkelt. | Krever registrering i Brønnøysund, styre, årsmøte og regnskap |
| Forening (vannlag uten økonomisk formål) | Enkelt å stifte | Mindre egnet når medlemmene eier anlegg og deler kostnader, og eierskapet til anlegget blir uklart |
| Tinglyst sameieavtale uten egen juridisk person | Billig og enkelt | Vanskelig å peke ut vannverkseier og inngå avtaler. Det er tungvint ved salg av eiendom. |

## Eierskap og grenser

```mermaid
flowchart LR
  subgraph Felles["Eies av vannverket (SA)"]
    I[Inntak og filter] --> H[Hovedledning Ø90] --> M[Manifold med ventiler og måler]
  end
  subgraph NN["Eies i fellesskap av Nordmannsnes 1 og 2"]
    N[Felles Ø50]
  end
  subgraph Hus["Eies av hver husstand"]
    S[Egen stikkledning fra manifold] --> HI[Husinstallasjon: PRV, UV, filter]
  end
  M --> S
  M --> N --> HI
```

- **Grensen** mellom fellesanlegget og husstanden går ved utløpsventilen i manifolden. Ventilen er felles, og ledningen etter den tilhører husstanden.
- Vannverket har rett til å stenge ventilen ved avvik, lekkasje eller mislighold.

## Kostnadsfordeling (forslag)

| Kostnad | Fordeling |
|---|---|
| Inntak, hovedledning, manifold, felles søknader og prosjektering | Likt per tilknytning (12 andeler) |
| Egen stikkledning, landtak og husinstallasjon | Hver husstand selv |
| Felles Ø50 til Nordmannsnes | Likt mellom de to husstandene |
| Drift og vedlikehold av fellesanlegget, prøvetaking og forsikring | Fast årlig andel per tilknytning. Eventuelt et tillegg etter forbruk hvis det måles. |
| Senere tilknytninger | Tilknytningsavgift som speiler andelen av fellesanlegget, vedtatt av årsmøtet |

Et alternativ er å vekte andelen av fellesanlegget etter avstand eller beredskapsbehov. Det gir mer rettferdig fordeling, men mer administrasjon. Anbefalingen er like andeler.

## Dokumenter

- [Vedtekter – utkast](vedtekter-utkast.md)
- [Avtalemaler](avtalemaler.md): grunneieravtale, tilknytningsavtale og ledningsrett

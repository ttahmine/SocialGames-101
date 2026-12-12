# Clemens et al. (2026): dictator games with partners from different nations and moral positions (Studies 1 and 3)

Clemens, Siol, Grigoryan, Glöckner & Dorrough (2026). Prosociality in times of war. *Journal of Experimental
Social Psychology*. Volume and DOI to be confirmed. Data and materials: [OSF c4xhy](https://osf.io/c4xhy/).

> **Studies 1 and 3: order recorded.** The authors sent the raw Qualtrics exports of Studies 1 and 3 in December
> 2026; the games are in the order each participant saw them (`original_data/display_order_study*.csv`).
>
> **Study 2 is left out.** Its eight games were shown in random order, the shared data do not record that order, and
> the authors told us in December 2026 that the raw data of Study 2 are lost. Following the SocialGames-101 rule for
> such cases, Study 2 (422 participants, 3,376 decisions) is not included. Its data are on OSF.

**Question:** do people share less with partners from another nation, or with a different position on the war in
Ukraine?

| File | Experiment | Participants | Decisions |
|---|---|---|---|
| `processed_data/exp2.csv` | Study 1, hypothetical games (167 in German, 168 in Serbian) | 335 | 2,010 |
| `processed_data/exp3.csv` | Study 3, UK, fictional planet, in English | 421 | 1,684 |

The files keep the names they had when Study 2 was `exp1.csv`.

## Design of Study 1

- **Sample:** online panels in Germany and Serbia (2023), each in its own language.
- **Before the games:** the participant's country and whether they think Russia's military actions in Ukraine are
  justified or unjustified.
- **Game:** six **hypothetical** dictator games (the screens say the decisions do not affect the payment; 10 Taler
  are to be imagined as 1 euro). The partner is from Russia, Germany or Serbia and holds Russia's military actions
  justified or unjustified (`partner_type`).
- **Order:** the six games in random order, and the identity questionnaire before or after the games (`treatment`);
  both recorded.

## Design of Study 3

- **Sample:** Prolific, UK (2025), in English. Incentivized (1 Taler = 0.5 pence).
- **Story:** the participant is placed in the Brown or Purple nation of the fictional planet Erion, reads about a war
  between the Greens and the Blues, and is placed in the group that holds the attacker's actions justified or
  unjustified (2 × 2 × 2 conditions). Two ratings of the attacker's actions and a check of the two group
  memberships follow.
- **Game:** four dictator games with a Brown or Purple alien who holds the actions justified or unjustified, in
  random order (recorded).
- **Wording:** every screen comes from the authors' Qualtrics file (`original_data/alien_Study3.qsf`, sent in
  December 2026), with each participant's condition piped in. The feedback after the group check follows the
  survey's own rule ("This is correct!" or "This is incorrect!").

## Records

`text` is in the participant's language: the country and opinion answers (unmarked; in Study 3 the story and the
group check instead), the game instructions, and for each game the partner description, the transfer request and the
transfer, written with the slider's label ("abgegebene Taler: <<20>>", "predati taliri: <<20>>", "transferred
Talers: <<20>>").

## Limitations and guesses

- **Wording from screenshots.** The Study 1 prints have no text layer; the wording was transcribed and
  checked by eye. The German Study 1 game screens also match the question labels of the raw export. The Serbian
  Study 1 print is a live run: one game screen (partner from Russia, justified) asks for the transfer in other words
  than the other five, and the records keep that.
- **Study 3: OSF print differs.** The print on OSF is an earlier version: its Brown nation page has the Purple
  nation's text. The records follow the Qualtrics file, which was last changed before the first response.
- **Not included:** the pilot (hypothetical decisions) and Study 2 (order lost, see above).

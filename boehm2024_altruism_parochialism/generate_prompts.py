"""Böhm, Glowacki, Rusch & Thielmann: untangling altruism and parochialism in intergroup conflict, Studies 1-3 and 5:
the study-specific part of the prompts. The shared rules and the record format are in scripts/render_prompts.py.
Standard library only; never trains a model.

Both studies ran online on Prolific, in English, with pictures (slider scales, group symbols) left out of the text.

Study 3 (exp1): US Democrats and Republicans. The screen texts are copied from the survey itself
(original_data/survey_study3_sosci.xml, the SoSci Survey project file sent by Isabel Thielmann on 2026-12-03), which
fills in the participant's party and picks the version of decision tasks 1 and 2: the individual SVO slider (points
between oneself and an unknown other, or a member of one's own party) and the group SVO slider (points between a
member of one's own party and a member of the other party), in either order. Decision task 3 is an intergroup game
(IPD-MD): 10 points split between keeping, Project A (own team) and Project B (own team, at the cost of the other
team). The survey says "points" where the authors' instruction PDF says "tokens"; the survey is followed.

Study 5 (exp2): four blocks of six SVO slider items, the group SVO (between a member of the own group and a member of
the other group) and the individual SVO (between oneself and a member of the own group), each for the group pairing
ranked highest and lowest, with either kind first. The survey (original_data/survey_study5_sosci.pdf, sent by Isabel
Thielmann in December 2026) opens the first kind with "You can earn real money!" and the second with "They are
different from the previous ones! You can earn real money again."; the six items were always in the same order.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'boehm2024_altruism_parochialism'
FIELDS = standard_fields(['participant_id', 'session_status', 'treatment', 'role', 'game', 'stage', 'round',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response', 'age', 'gender', 'education',
                          'political_party'])

# The six primary SVO Slider items (Murphy et al., 2011): nine (top, bottom) allocations each, left to right.
SVO_ITEMS = [
    [(85, 85), (85, 76), (85, 68), (85, 59), (85, 50), (85, 41), (85, 33), (85, 24), (85, 15)],
    [(85, 15), (87, 19), (89, 24), (91, 28), (93, 33), (94, 37), (96, 41), (98, 46), (100, 50)],
    [(50, 100), (54, 98), (59, 96), (63, 94), (68, 93), (72, 91), (76, 89), (81, 87), (85, 85)],
    [(50, 100), (54, 89), (59, 79), (63, 68), (68, 58), (72, 47), (76, 36), (81, 26), (85, 15)],
    [(100, 50), (94, 56), (88, 63), (81, 69), (75, 75), (69, 81), (63, 88), (56, 94), (50, 100)],
    [(100, 50), (98, 54), (96, 59), (94, 63), (93, 68), (91, 72), (89, 76), (87, 81), (85, 85)],
]

# ---- Study 3 (original_data/survey_study3_sosci.xml). {OWN}/{OTHER}: the participant's party and the other one.
S3_WELCOME = """Welcome
Thank you for showing interest in this study on political orientation and human decision making. The study is carried out by Prof. Dr. Robert Böhm (RWTH Aachen University, Germany) and Dr. Isabel Thielmann (University of Koblenz-Landau, Germany).
Before you start, please read the following instructions carefully!
Procedure
The study constitutes multiple parts in which you will make decisions regarding the distribution of money between yourself and other participants.
Completion of the study will take about 10 to 15 minutes. Please complete the study in one go and avoid any disturbances or interruptions while you are working on the study. Note that your data will be kept confidential and handled entirely anonymous.
Participation is restricted to citizens of the United States of America.
Your Payoff
At the end of the study, we will randomly select 140 participants (i.e., every third person) who will receive a bonus payment of up to $3.00 in addition to the usual fee for this study. The bonus payment depends on your own decisions as well as the decisions of other participants in this study (see information during the study). The money will be transferred via your Prolific account.
Attention: Please do not click “back” or “refresh” in your browser because this can result in data loss. Also we kindly ask you not to use a smartphone or tablet to complete the study. Thank you very much for your cooperation!
Please click “next” to begin with the study."""
S3_GROUP = """Your Group
Thank you very much for completing your personal information!
Regarding your political orientation, you have indicated that you are a supporter of the {OWN}. For some of the following tasks, your political orientation will be relevant and serve as your group membership. In other words, in some of the following tasks you act as a member of the group {OWN}. Participants supporting the {OTHER} are in another group.
The group memberships will be indicated as follows:
= {OWN} (your group)
= {OTHER} (other group)
You will receive more detailed information before each task starts.
If you have read and understood the instructions, please click “next”."""
S3_ATTENTION = 'Please read the following instructions carefully! You can earn real money!'
S3_PAY_ISVO = """The points you are distributing are worth real money. In particular: 10 points = $0.10.
For payment, you will be randomly assigned to either the role of the sender or the recipient after the study has been completed. That is, one randomly chosen decision of a sender in each dyad will be relevant for payment of the sender and the recipient.
If you have read and understood the instructions, please click “next” to begin with the first trial."""
S3_PAY_GSVO = """The points are worth real money. In particular: 10 points = $0.10.
At the end of the study, one decision of the allocator will be randomly selected and be relevant for payment of the recipients. Therefore, it will also be randomly determined whether you will act as the allocator or as one of the recipients for payment. The allocator receives a fixed payoff of $1.00, independent of his or her allocation.
If you have read and understood the instructions, please click “next” to begin with the first trial."""
# The individual SVO screen: texts svo_intro_1st/_2nd (unknown other) and svo_intro_in-group_1st/_2nd.
S3_ISVO_INTRO = """Decision Task {K}
""" + S3_ATTENTION + """
In this decision task you will be randomly assigned to another person who also participates in this study and whom we will simply call the “other” in what follows. You do not know this person and you will not knowingly meet him or her.{BOTH}
There is a sender and a recipient. You are asked to make 6 decisions as a sender.
The sender can distribute points between herself and the recipient. Hence, your task in each of the following 6 trials is to indicate which distribution of points you prefer most. There is no right or wrong answer – only your personal preference counts.{SECOND}
For example:
In this example, the check mark on the scale indicates that you (as sender) would obtain 50 points whereas the other (as recipient) would obtain 40 points. Your choice as a sender does hence influence the amount of points you and the other receive.
""" + S3_PAY_ISVO
S3_ISVO_BOTH = ' Both of you are members of the group {OWN}.'
S3_ISVO_SECOND = ('\nThis decision task is very similar to the first task. However, this time you will not distribute points '
                  'between two other persons. Rather, you will distribute points between yourself and another person.')
# The group SVO screen: texts group_svo_intro_1st/_2nd.
S3_GSVO_INTRO = """Decision Task {K}
""" + S3_ATTENTION + """
For this decision task you will be randomly assigned to two other persons of whom one is a member of your own group {OWN} and the other is a member of the other group {OTHER}. You do not know the persons and you will also not knowingly meet them.
There is one allocator and two recipients. You will make 6 decisions in the role of the allocator.
The allocator is asked to distribute points between the two recipients. Hence, your task in each of the following 6 trials is to indicate which distribution of points you prefer most. There is no right or wrong answer – only your personal preference counts.{SECOND}
For example:
In this example, the check on the scale indicates that the member of your group {OWN} would receive 50 points whereas the member of the other group {OTHER} would receive 40 points. Your choice as an allocator hence influences the amount of points both persons receive.
""" + S3_PAY_GSVO
S3_GSVO_SECOND = ('\nThis decision task is very similar to the first task. However, this time you will not distribute points '
                  'between yourself and another person. Rather, you will be asked to distribute points between two other '
                  'persons: one member of your own group {OWN} and one member of the other group {OTHER}.')
S3_TRIAL = """Decision Task {K}
Decision {J} of 6
Which distribution of points do you prefer? Please mark the corresponding position on the scale to select the distribution of your choice."""
S3_TASK = """Decision Task 3
""" + S3_ATTENTION + """
In this decision task, all participants will be randomly assigned to a team consisting of 3 participants of the same group. That is, you are in a team with two other members of your group {OWN}. Your team will be assigned to a team of the other group {OTHER}.
You do neither know the members of your own team {OWN} nor the members of the other team {OTHER} and you will also not knowingly meet anyone.
Each team member receives 10 points. You can anonymously and independently of all other persons decide what you would like to do with your 10 points. You have several options which, in turn, influence your own payoff as well as the payoff of the members of your team {OWN} and the other team {OTHER}. Likewise, the decisions of the members of your team {OWN} and the other team {OTHER} influence your personal payoff.
Note that the points are worth real money. That is, 10 points = $1.00.
On the following page you will receive more detailed information on the available options.
If you have read and understood the instructions, please click “next”."""
S3_TABLE = """For each point you... | you receive | the members of your team {OWN} receive | the members of the other team {OTHER} lose
...keep | +1 point | 0 points | 0 points
...invest in Project A | +0.5 points | +0.5 points | 0 points
...invest in Project B | +0.5 points | +0.5 points | −0.5 points"""
S3_RULES = """Rules for Decision Task 3
In deciding what to do with your 10 points, you have the following options. Note that you can allocate all points to one option or distribute the points between the available options.
• For each point kept, you receive 1 point.
• For each point invested in Project A, your team {OWN} receives 1.5 points. The total amount of points your team invests in Project A will be distributed equally among all team members. For each point invested in Project A you will hence personally receive 0.5 points (no matter which team member invested).
• For each point invested in Project B your team {OWN} receives 1.5 points. The total amount of points your team invests in Project B will be distributed equally among all team members. For each point invested in Project B you will hence personally receive 0.5 points. Additionally, for each point invested in Project B −1.5 points will be subtracted from the other team {OTHER}. In turn, every member of the other team {OTHER} loses −0.5 points for each point your team {OWN} invests in Project B.

Overview:
""" + S3_TABLE + """

That is:
• Points you keep result in a personal profit for you.
• Points the members of your team {OWN} invest in Project A or Project B result in a profit for all members of your team {OWN}.
• Points the members of your team {OWN} invest in Project B result in a loss for all members of the other team {OTHER}.
• Points the members of the other team {OTHER} invest in Project B result in a loss for all members of your team {OWN}.
If you have read and understood the instructions, please click “next”."""
S3_DECISION = """Decision Task 3
The question now is: What do you want to do with your 10 points?
As a reminder: You can either allocate all points to one option or you can freely distribute the points among the options available. The values have to lie in a range between 0 and 10 and in total amount to 10.

Here again the overview:
""" + S3_TABLE
# The entry labels are in the first person ('I keep [ ] points for myself.'); the text uses the second person.
S3_OPTIONS = ('You keep {} points for yourself.', 'You invest {} points in Project A.',
              'You invest {} points in Project B.')
PARTY = {'democrat': ('Democrats', 'Republicans'), 'republican': ('Republicans', 'Democrats')}

# ---- Study 2 (original_data/survey_study2_sosci_german.pdf, the SoSci Survey print view sent by Isabel Thielmann on
# 2026-12-02). Football fans of FC Schalke 04 and Borussia Dortmund, in German. {GROUP_L}/{GROUP}: the participant's
# club (long and short name), {OTHER_L}/{OTHER}: the other club. Navigation lines ('Bitte wählen Sie "Weiter" ...',
# 'Wenn Sie die Instruktionen gelesen und verstanden haben, wählen Sie bitte "weiter" ...') are left out (rule 5).
S2_WELCOME = """Willkommen
Vielen Dank für Ihr Interesse an dieser Studie zum Entscheidungsverhalten von Fußballfans. Die Studie wird unter der Leitung von Prof. Dr. Robert Böhm (RWTH Aachen) und Dr. Isabel Thielmann (Universität Koblenz-Landau) durchgeführt.
Bitte nehmen Sie nur Teil, wenn Sie sich als Fan der Fußballclubs FC Schalke 04 oder Borussia 09 Dortmund bezeichnen würden.
Zum Ablauf
Die Studie umfasst mehrere Teile, in denen Sie Entscheidungen über die Aufteilung von Geldbeträgen treffen werden. Insgesamt wird die Bearbeitung ca. 10-15 Minuten in Anspruch nehmen. Dabei ist es wichtig, dass Sie die Studie ungestört und ohne Unterbrechungen durchführen. Ihre Angaben werden anonymisiert ausgewertet und nicht an Dritte weitergegeben.
Ihr Verdienst
Durch das Bearbeiten der Studie können Sie bis zu 35 Euro verdienen!
Unter allen TeilnehmerInnen werden 30 Personen (ca. jede/r Fünfte) zufällig ausgewählt, die den Geldbetrag ausgezahlt bekommen, der sich aus den eigenen Entscheidungen und den Entscheidungen zufällig zugeordneter, anderer TeilnehmerInnen ergibt.
(Beachten Sie: Da Ihnen das Geld direkt auf Ihr Konto überwiesen wird, ist es notwendig, dass Sie uns im Falle eines Gewinns Ihre Kontodaten mitteilen. Diese Daten werden selbstverständlich nicht an Dritte weitergegeben und nach der Gewinnauszahlung sofort wieder gelöscht.)
Achtung: Bitte achten Sie darauf, während der Durchführung der Studie nicht "zurück" oder "aktualisieren" in Ihrem Browser zu klicken, da die Speicherung der Daten dadurch gestört werden kann. Außerdem bitten wir Sie, die Studie über einen Computer und nicht über ein Smartphone oder Tablet durchzuführen. Vielen Dank!
Viel Spaß bei der Bearbeitung!"""
# The first paragraph of the identification page (its four rating items are left out).
S2_FAN = """Ihre Zugehörigkeit zur Fan-Gemeinde
Ihren Angaben haben wir entnommen, dass Sie zur Fan-Gemeinde des Fußballvereins {GROUP_L} (im Folgenden "{GROUP}" genannt) gehören."""
S2_INCENTIVE = """Vergütung in den Entscheidungsaufgaben
Im Folgenden bitten wir Sie, insgesamt 3 Entscheidungsaufgaben zu bearbeiten. In allen Aufgaben geht es um echtes Geld.
Nach Abschluss der Studie wählen wir 30 TeilnehmerInnen zufällig aus, die einen Geldbetrag gemäß ihrer eigenen Entscheidungen und der Entscheidungen anderer, zufällig ausgewählter Personen tatsächlich ausgezahlt bekommen. Dazu wählen wir aus jeder der 3 Entscheidungsaufgaben genau 1 Entscheidung zufällig aus, die auszahlungsrelevant wird."""
S2_ATTENTION = 'Lesen Sie die folgenden Regeln bitte aufmerksam! Sie können echtes Geld verdienen!'
S2_EXAMPLE_I = """Hier ein Beispiel:
Wie Sie an dem Kreuz erkennen können, würden Sie (als Sender) in diesem Beispiel 50 Punkte erhalten, während der/die Andere (als Empfänger) 40 Punkte erhält. Ihre Entscheidung als Sender beeinflusst also die Punkte, die Sie selbst und der/die Andere erhalten.
Zur Erinnerung: Die aufzuteilenden Punkte sind Geld wert. Es gilt: 10 Punkte = 1,00 Euro.
Nach Abschluss der Studie wird zufällig eine Entscheidung des Senders ausgewählt, die für den Sender und den Empfänger auszahlungsrelevant wird."""
S2_ISVO_INTRO = """Entscheidungsaufgabe {K}
""" + S2_ATTENTION + """
Für diese Entscheidungsaufgabe werden Sie zufällig einer anderen Person zugeordnet, die ebenfalls an dieser Studie teilnimmt und die wir im Folgenden einfach der/die Andere nennen werden. Die Person ist Ihnen unbekannt und Sie werden ihm/ihr auch nicht wissentlich begegnen.
Es gibt einen Sender und einen Empfänger. Sie werden insgesamt 6 Entscheidungen in der Rolle des Senders treffen. Erst nach Abschluss der Studie wird zufällig entschieden, ob Sie die Rolle des Senders oder des Empfängers erhalten.
{MIDDLE}
""" + S2_EXAMPLE_I
S2_ISVO_FIRST = ('Der Sender entscheidet über die Aufteilung von Punkten zwischen sich selbst und dem Empfänger. Ihre '
                 'Aufgabe besteht also darin, für jede der folgenden 6 Fragen anzugeben, welche Punkteaufteilung Sie am '
                 'meisten präferieren. Es gibt keine richtigen oder falschen Antworten – es geht ausschließlich um Ihre '
                 'persönliche Präferenz.')
S2_ISVO_SECOND = ('Diese Entscheidungsaufgabe ist also ähnlich zu Entscheidungsaufgabe 1. Allerdings werden Sie diesmal '
                  'nicht über die Aufteilung von Punkten zwischen zwei anderen Personen entscheiden, sondern über die '
                  'Aufteilung von Punkten zwischen sich selbst und einer anderen Person.')
S2_GROUP = """Ihre Gruppenzugehörigkeit
Für einige der folgenden Entscheidungsaufgaben ist Ihre Mitgliedschaft in der Fan-Gemeinde des Fußballvereins {GROUP_L} (im Folgenden {GROUP} genannt) von Bedeutung. Genauer gesagt stellt die Fan-Gemeinde des Fußballvereins {GROUP} Ihre Gruppe für die folgende Aufgabe dar.
Das heißt, Sie (und TeilnehmerInnen dieser Studie, die der gleichen Fan-Gemeinde angehören) sind Mitglieder der {GROUP} Fans. Die andere Gruppe setzt sich zusammen aus Mitgliedern der {OTHER_L} Fans (im Folgenden {OTHER} genannt).
Die Gruppenzugehörigkeiten werden wir Ihnen wie folgt anzeigen:
= {GROUP} (Ihre Gruppe)
= {OTHER} (andere Gruppe)
Die anderen {GROUP} Fans sowie die {OTHER} Fans sind Ihnen unbekannt und Sie werden ihnen auch nicht wissentlich begegnen."""
S2_GSVO_INTRO = """Entscheidungsaufgabe {K}
""" + S2_ATTENTION + """
Für diese Entscheidungsaufgabe werden Sie zufällig zwei anderen Personen zugeordnet, wovon eine Person ein Mitglied der {GROUP} Fans und die andere Person ein Mitglied der {OTHER} Fans ist. Die Personen sind Ihnen unbekannt und Sie werden ihnen auch nicht wissentlich begegnen.
Es gibt einen Verteiler und zwei Empfänger. Sie werden insgesamt 6 Entscheidungen in der Rolle des Verteilers treffen. Erst nach Abschluss der Studie wird zufällig {DECIDED}, ob Sie die Rolle des Verteilers oder einer der beiden Empfänger erhalten.
{MIDDLE}
Hier ein Beispiel:
Wie Sie an dem Kreuz erkennen können, würde das Mitglied der {GROUP} Fans in diesem Beispiel 50 Punkte erhalten, während das Mitglied der {OTHER} Fans 40 Punkte erhält. Ihre Entscheidung als Verteiler beeinflusst also die Punkte, die die beiden Empfänger erhalten.
Zur Erinnerung: Die aufzuteilenden Punkte sind Geld wert. Es gilt: 10 Punkte = 1,00 Euro.
Nach Abschluss der Studie wird zufällig eine Entscheidung des Verteilers ausgewählt, die für die Empfänger auszahlungsrelevant wird. Der Verteiler erhält eine fixe Auszahlung von 10 Euro, unabhängig von der eigenen Aufteilungsentscheidung."""
S2_GSVO_FIRST = ('Der Verteiler entscheidet über die Aufteilung von Punkten zwischen den beiden Empfängern. Ihre Aufgabe '
                 'besteht also darin, für jede der folgenden 6 Fragen anzugeben, welche Punkteaufteilung zwischen den '
                 'beiden Empfängern Sie am meisten präferieren. Es gibt keine richtigen oder falschen Antworten – es '
                 'geht ausschließlich um Ihre persönliche Präferenz.')
# "sich selbt" on screen: corrected to "sich selbst".
S2_GSVO_SECOND = ('Diese Entscheidungsaufgabe ist also ähnlich zu Entscheidungsaufgabe 1. Allerdings werden Sie diesmal '
                  'nicht über die Aufteilung von Punkten zwischen sich selbst und einer anderen Person entscheiden, '
                  'sondern über die Aufteilung von Punkten zwischen zwei anderen Personen: einem Mitglied der {GROUP} '
                  'Fans und einem Mitglied der {OTHER} Fans.')
S2_TRIAL = """Entscheidungsaufgabe {K}
Aufteilung {J} von 6
Welche Verteilung der Punkte präferieren Sie? Bitte setzen Sie ein Kreuz an der entsprechenden Stelle, indem Sie die Skala anklicken."""
S2_TASK = """Entscheidungsaufgabe 3
""" + S2_ATTENTION + """
In dieser Entscheidungsaufgabe werden alle TeilnehmerInnen dieser Studie zufällig einem Team zugeordnet, das sich aus 3 TeilnehmerInnen der gleichen Fan-Gemeinde zusammensetzt. Das bedeutet, Sie bilden mit zwei anderen Mitgliedern der {GROUP} Fans ein Team. Ihr Team wird einem Team der {OTHER} Fans zugeordnet.
Die Mitglieder Ihres Teams {GROUP} und des anderen Teams {OTHER} sind Ihnen unbekannt und Sie werden ihnen auch nicht wissentlich begegnen.
Jedes Teammitglied erhält 10 Punkte, die Geld wert sind. Sie werden anonym und unabhängig von allen anderen Personen entscheiden, was Sie mit Ihren 10 Punkten machen wollen. Hierfür stehen Ihnen mehrere Optionen zur Auswahl, die sowohl Ihren persönlichen Verdienst als auch den Verdienst Ihrer Teammitglieder {GROUP} und der Mitglieder des anderen Teams {OTHER} beeinflussen. Ebenso beeinflussen die Entscheidungen Ihrer Teammitglieder {GROUP} und der Mitglieder des anderen Teams {OTHER} Ihren persönlichen Verdienst."""
S2_TABLE = """Für jeden Punkt, den Sie... | erhalten Sie | erhalten die Mitglieder Ihres Teams {GROUP} | verlieren die Mitglieder des anderen Teams {OTHER}
...behalten | +1,00 € | 0,00 € | 0,00 €
...ins Projekt investieren | +0,50 € | +0,50 € | −0,50 €"""
# "investieren Punkt" on screen: corrected to "investierten Punkt"; the last bullets end without a full stop on screen.
S2_RULES = """Regeln für Entscheidungsaufgabe 3
Sie haben folgende Optionen, was Sie mit Ihren 10 Punkten machen können. Dabei können Sie alle Punkte einer Option übertragen oder die Punkte beliebig zwischen den Optionen aufteilen.
• Für jeden Punkt, den Sie für sich selbst behalten, erhalten Sie 1,00 Euro.
• Für jeden Punkt, den Sie ins Projekt investieren, erhält Ihr Team {GROUP} 1,50 Euro. Die Summe der von allen Teammitgliedern ins Projekt investierten Punkte wird gleichmäßig unter den Teammitgliedern aufgeteilt. Für jeden ins Projekt investierten Punkt erhalten Sie persönlich also 0,50 Euro (egal von welchem Teammitglied investiert). Zusätzlich werden für jeden ins Projekt investierten Punkt dem anderen Team {OTHER} −1,50 Euro abgezogen. Jedes Mitglied des Teams {OTHER} verliert also −0,50 Euro für jeden von Ihrem Team {GROUP} ins Projekt investierten Punkt.

Hier ein Überblick:
""" + S2_TABLE + """

Das heißt:
• Punkte, die Sie behalten, führen zu einem Gewinn für Sie persönlich.
• Punkte, die die Mitglieder Ihres Teams {GROUP} ins Projekt investieren, führen zu einem Gewinn für alle Mitglieder Ihres Teams {GROUP}.
• Punkte, die die Mitglieder Ihres Teams {GROUP} ins Projekt investieren, führen zu einem Verlust für alle Mitglieder des anderen Teams {OTHER}.
• Punkte, die die Mitglieder des anderen Teams {OTHER} ins Projekt investieren, führen zu einem Verlust für alle Mitglieder Ihres Teams {GROUP}."""
S2_DECISION = """Entscheidungsaufgabe 3
Die Frage ist nun: Was möchten Sie mit Ihren 10 Punkten machen?
Zur Erinnerung: Sie können alle Punkte einer Option übertragen oder die Punkte beliebig zwischen den Optionen aufteilen. Die Zahlen müssen zwischen 0 und 10 liegen und die Summe muss insgesamt 10 ergeben.

Hier nochmal der Überblick von vorher:
""" + S2_TABLE
# The entry labels are in the first person ('Ich behalte [ ] Punkte für mich selbst.'); the text uses the second person.
S2_OPTIONS = ('Sie behalten {} Punkte für sich selbst.', 'Sie investieren {} Punkte ins Projekt.')
CLUB = {'schalke': ('FC Schalke 04', 'Schalke'), 'borussia': ('Borussia Dortmund', 'BVB')}
OTHER_CLUB = {'schalke': 'borussia', 'borussia': 'schalke'}

# ---- Study 1 (original_data/study1_screens_german.pdf, screenshots of the first-wave SoSci Survey sent by Isabel
# Thielmann on 2026-12-02). Students of business (SOWI) and engineering (ING), in German. The screenshots show the
# version for a SOWI student with the group SVO first; {GROUP}/{GROUP_L}: the participant's field (short, long),
# {OTHER}/{OTHER_L}: the other field. Navigation lines are left out (rule 5).
S1_FIELD = {'business': ('SOWI', 'Sozial- oder Wirtschaftswissenschaften'),
            'engineering': ('ING', 'Ingenieurswissenschaften')}
S1_OTHER = {'business': 'engineering', 'engineering': 'business'}
# "bekommen für Ihre Teilnahme" on screen (the TeilnehmerInnen's own participation): corrected to "ihre".
S1_WELCOME = """Herzlich willkommen!
Vielen Dank für Ihr Interesse an dieser Studie zum menschlichen Entscheidungsverhalten. Die Studie wird unter der Leitung von Prof. Robert Böhm (RWTH Aachen) und Dr. Isabel Thielmann (Universität Koblenz-Landau) durchgeführt.
Zum Ablauf
Die Studie umfasst insgesamt zwei Teile, die in einem zeitlichen Abstand von 2 Wochen durchgeführt werden.
Im ersten Teil der Studie werden Sie gebeten, einige Entscheidungsaufgaben zu bearbeiten sowie eine Reihe von Aussagen dahingehend zu beurteilen, wie sehr diese auf Sie persönlich zutreffen. Insgesamt wird die Bearbeitung des ersten Teils ca. 25-30 Minuten in Anspruch nehmen.
Im zweiten Teil der Studie, zu dem wir Sie in 2 Wochen per E-Mail einladen werden, geht es erneut um Ihr Verhalten in konkreten Entscheidungssituationen. Dies wird noch einmal ca. 15 Minuten in Anspruch nehmen.
Ihr Verdienst
Durch das Bearbeiten beider Teile der Studie verdienen Sie mindestens 8 Euro!
Alle TeilnehmerInnen, die beide Teile der Studie vollständig bearbeiten, bekommen für ihre Teilnahme 8 Euro in bar ausgezahlt. Außerdem bekommt jede/r Dritte einen zusätzlichen Geldbetrag in variabler Höhe (durchschnittlich ca. 9 Euro) ausgezahlt, der sich aus den eigenen Entscheidungen und den Entscheidungen zufällig zugeordneter, anderer TeilnehmerInnen ergibt.
(Beachten Sie: Das Geld kann nur an Sie persönlich an der RWTH Aachen ausgezahlt werden!)
Ihre Registrierung
Damit wir Sie per E-Mail zum zweiten Teil der Studie einladen können, bitten wir Sie, im Folgenden Ihre E-Mail-Adresse anzugeben und sich damit für unsere Studie zu registrieren. Sie erhalten dann innerhalb weniger Minuten von uns eine E-Mail mit dem Link zum ersten Teil der Studie. Beachten Sie, dass Ihre E-Mail-Adresse selbstverständlich getrennt von Ihren übrigen Daten abgespeichert und nicht an Dritte weitergegeben wird."""
S1_BACK = """Herzlich willkommen zurück!
Vielen Dank für Ihre Registrierung zu unserer Studie!
In diesem ersten Teil der Studie bitten wir Sie, Entscheidungen über die Aufteilung von Geldbeträgen zu treffen sowie verschiedene Aussagen dahingehend zu beurteilen, wie sehr diese auf Sie persönlich zutreffen. Die Bearbeitung wird ca. 25-30 Minuten in Anspruch nehmen. Dabei ist es wichtig, dass Sie die Studie ungestört und ohne Unterbrechungen durchführen.
Ihre Angaben werden anonymisiert gespeichert und ausgewertet. Zu keiner Zeit ist ein Rückschluss auf Ihre Person möglich.
Achtung: Bitte achten Sie darauf, während der Durchführung der Studie nicht "zurück" oder "aktualisieren" in Ihrem Browser zu klicken, da die Speicherung der Daten dadurch gestört werden kann. Außerdem bitten wir Sie, die Studie nicht über ein Smartphone durchzuführen. Vielen Dank!
Viel Spaß bei der Bearbeitung!"""
# The first sentence of the identification page (its four rating items are left out).
S1_FIELD_PAGE = """Ihre Zugehörigkeit zum Fachbereich
Ihren Angaben haben wir entnommen, dass Sie Studierende/r der Fachrichtung {GROUP_L} (im Folgenden "{GROUP}" genannt) sind."""
S1_INCENTIVE = """Vergütung in den Entscheidungsaufgaben
Im Folgenden bitten wir Sie, 3 Entscheidungsaufgaben zu bearbeiten. In allen Aufgaben geht es um die Aufteilung von Punkten zwischen zwei Personen.
In allen drei Aufgaben gilt: Die Punkte sind Geld wert! 50 Punkte = 1,00 Euro.
Nach Abschluss der Studie wählen wir 1/3 der TeilnehmerInnen zufällig aus, die einen Geldbetrag gemäß ihrer eigenen Entscheidungen und der Entscheidungen anderer, zufällig ausgewählter Personen ausgezahlt bekommen. Dazu wählen wir aus jeder der 3 Entscheidungsaufgaben genau 1 Entscheidung zufällig aus, die auszahlungsrelevant wird."""
S1_GROUP = """Gruppenzugehörigkeit
Für die folgende Entscheidungsaufgabe ist Ihre Zugehörigkeit zur Fachrichtung {GROUP_L} (kurz {GROUP}) von Bedeutung. Genauer gesagt stellt Ihre Fachrichtung Ihre Gruppe für die folgende Aufgabe dar.
Das heißt, Sie (und TeilnehmerInnen der gleichen Fachrichtung) sind Mitglieder der Gruppe {GROUP}.
Die andere Gruppe setzt sich zusammen aus Mitgliedern der Fachrichtung {OTHER_L} (im Folgenden {OTHER} genannt).
Die Mitglieder Ihrer Gruppe {GROUP} und der anderen Gruppe {OTHER} sind Ihnen unbekannt und Sie werden ihnen auch nicht wissentlich begegnen."""
S1_PAY = 'Zur Erinnerung: Die aufzuteilenden Punkte sind Geld wert. Es gilt: 50 Punkte = 1,00 Euro.'
S1_GSVO_INTRO = """Entscheidungsaufgabe 1
Lesen Sie die folgenden Regeln bitte aufmerksam! Sie können echtes Geld verdienen!
Für diese Entscheidungsaufgabe werden Sie zufällig zwei anderen Personen zugeordnet, wovon eine Person ein Mitglied Ihrer Gruppe {GROUP} und die andere Person ein Mitglied der anderen Gruppe {OTHER} ist. Die Personen sind Ihnen unbekannt und Sie werden ihnen auch nicht wissentlich begegnen.
Es gibt einen Verteiler und zwei Empfänger. Sie werden insgesamt 6 Entscheidungen in der Rolle des Verteilers treffen. Erst nach Abschluss der Studie wird zufällig ausgewählt, ob Sie die Rolle des Verteilers oder einer der beiden Empfänger erhalten.
Der Verteiler entscheidet über die Aufteilung von Punkten zwischen den beiden Empfängern. Ihre Aufgabe besteht also darin, für jede der folgenden 6 Fragen anzugeben, welche Punkteaufteilung zwischen den beiden Empfängern Sie am meisten präferieren. Es gibt keine richtigen oder falschen Antworten – es geht ausschließlich um Ihre persönliche Präferenz.
Hier ein Beispiel:
Wie Sie an dem Kreuz erkennen können, würde das Mitglied Ihrer Gruppe {GROUP} in diesem Beispiel 50 Punkte erhalten, während das Mitglied der anderen Gruppe {OTHER} 40 Punkte erhält. Ihre Entscheidung als Verteiler beeinflusst also die Punkte, die die beiden Empfänger erhalten.
""" + S1_PAY + """
Nach Abschluss der Studie wird zufällig eine Entscheidung des Verteilers ausgewählt, die für die Empfänger auszahlungsrelevant wird. Der Verteiler erhält eine fixe Auszahlung von 2,00 Euro, unabhängig von der eigenen Aufteilungsentscheidung."""
# "Es gibt Sender und einen Empfänger" on screen: corrected to "Es gibt einen Sender ...".
S1_ISVO_INTRO = """Entscheidungsaufgabe 2
Lesen Sie die folgenden Regeln bitte aufmerksam! Sie können echtes Geld verdienen!
Für diese Entscheidungsaufgabe werden Sie zufällig einer anderen Person zugeordnet, die ebenfalls an dieser Studie teilnimmt und die wir im Folgenden einfach der/die Andere nennen werden. Die Person ist Ihnen unbekannt und Sie werden ihm/ihr auch nicht wissentlich begegnen.
Es gibt einen Sender und einen Empfänger. Sie werden insgesamt 6 Entscheidungen in der Rolle des Senders treffen. Erst nach Abschluss der Studie wird zufällig entschieden, ob Sie die Rolle des Senders oder des Empfängers erhalten.
Diese Entscheidungsaufgabe ist also ähnlich zu Entscheidungsaufgabe 1. Allerdings werden Sie diesmal nicht über die Aufteilung von Punkten zwischen zwei anderen Personen entscheiden, sondern über die Aufteilung von Punkten zwischen sich selbst und einer anderen Person.
Hier ein Beispiel:
Wie Sie an dem Kreuz erkennen können, würden Sie (als Sender) in diesem Beispiel 50 Punkte erhalten, während der/die Andere (als Empfänger) 40 Punkte erhält. Ihre Entscheidung als Sender beeinflusst also die Punkte, die Sie selbst und der/die Andere erhalten.
""" + S1_PAY + """
Nach Abschluss der Studie wird zufällig eine Entscheidung des Senders ausgewählt, die für den Sender und den Empfänger auszahlungsrelevant wird."""
S1_TASK3_INTRO = """Entscheidungsaufgabe 3
Lesen Sie die folgenden Regeln bitte aufmerksam! Sie können echtes Geld verdienen!
Für diese Entscheidungsaufgabe werden Sie erneut zufällig zwei anderen Personen zugeordnet, wovon eine Person ein Mitglied Ihrer Gruppe {GROUP} und die andere Person ein Mitglied der anderen Gruppe {OTHER} ist. Die Personen sind Ihnen unbekannt und Sie werden ihnen auch nicht wissentlich begegnen.
Es gibt einen Verteiler und zwei Empfänger. Sie werden insgesamt 10 Entscheidungen in der Rolle des Verteilers treffen. Erst nach Abschluss der Studie wird zufällig entschieden, ob Sie die Rolle des Verteilers oder einer der beiden Empfänger erhalten.
""" + S1_PAY + """
Nach Abschluss der Studie wird zufällig eine Entscheidung des Verteilers ausgewählt, die für die Empfänger auszahlungsrelevant wird. Der Verteiler erhält eine fixe Auszahlung von 1,00 Euro, unabhängig von der eigenen Aufteilungsentscheidung."""
S1_TRIAL = """Entscheidungsaufgabe {K}
Aufteilung {J} von {N}
Welche Verteilung der Punkte präferieren Sie? Bitte setzen Sie ein Kreuz an der entsprechenden Stelle, indem Sie die Skala anklicken."""
# Decision task 3 (seven between-group orientations): the seven (own group, other group) allocations of each item,
# left to right, as on screen, and the orientation each one stands for (the authors code the choice by orientation).
SEVEN_ITEMS = [
    [(36, 44), (47, 32), (25, 45), (44, 36), (31, 47), (44, 24), (34, 34)],
    [(38, 42), (45, 35), (47, 28), (34, 34), (29, 47), (42, 22), (22, 42)],
    [(38, 42), (37, 37), (47, 28), (31, 47), (24, 44), (43, 37), (44, 24)],
    [(38, 38), (45, 35), (45, 25), (47, 30), (36, 44), (25, 45), (28, 47)],
    [(23, 43), (45, 25), (28, 47), (35, 35), (42, 38), (34, 46), (47, 32)],
    [(47, 29), (43, 37), (32, 47), (46, 26), (35, 35), (24, 44), (37, 43)],
    [(43, 23), (36, 36), (44, 36), (47, 29), (37, 43), (26, 46), (30, 47)],
    [(42, 38), (32, 47), (37, 37), (46, 26), (47, 30), (34, 46), (23, 43)],
    [(30, 47), (47, 31), (46, 34), (22, 42), (43, 23), (35, 45), (36, 36)],
    [(46, 34), (29, 47), (38, 38), (35, 45), (47, 31), (42, 22), (26, 46)],
]


def orientation_option(item, label):
    """The allocation of a task-3 item that stands for an orientation (sevenO codes), from the item's numbers."""
    opts = SEVEN_ITEMS[item - 1]
    pick = {'max own': lambda: max(opts, key=lambda o: o[0]), 'max other': lambda: max(opts, key=lambda o: o[1]),
            'max joint own': lambda: max((o for o in opts if o[0] > o[1]), key=sum),
            'max joint other': lambda: max((o for o in opts if o[1] > o[0]), key=sum),
            'min diff': lambda: next(o for o in opts if o[0] == o[1]),
            'max rel own': lambda: max(opts, key=lambda o: o[0] - o[1]),
            'max rel other': lambda: max(opts, key=lambda o: o[1] - o[0])}
    return pick[label]()


def s1_names(field):
    (group, group_l), (other, other_l) = S1_FIELD[field], S1_FIELD[S1_OTHER[field]]
    return dict(GROUP=group, GROUP_L=group_l, OTHER=other, OTHER_L=other_l)


def s1_question(kind, item, field, k):
    """A Study 1 slider screen; the allocations are written out with the slider's row labels (the scale is a
    picture)."""
    names = s1_names(field)
    if kind == 'isvo':
        top, bottom, options, n = 'Sie erhalten', 'Der/Die Andere erhält', SVO_ITEMS[item - 1], 6
    else:
        top = f"Mitglied Ihrer Gruppe {names['GROUP']} erhält"
        bottom = f"Mitglied der anderen Gruppe {names['OTHER']} erhält"
        options, n = (SVO_ITEMS[item - 1], 6) if kind == 'gsvo' else (SEVEN_ITEMS[item - 1], 10)
    listed = ', '.join(f'{a}/{b}' for a, b in options)
    return fill(S1_TRIAL, K=k, J=item, N=n) + f'\nOptionen ({top} / {bottom}): {listed}.'


def s1_field(rows):
    own = next(shared.parts(r['partner_type'])['partner_1_type_1'] for r in rows if r.get('partner_type'))
    return next(key for key, (short, _) in S1_FIELD.items() if short == own)


def s1_before(event, previous, rows):
    if event['round'] != '1':
        return []
    names = s1_names(s1_field(rows))
    if event['stage'] == 'gsvo':
        return [fill(S1_GROUP, **names), fill(S1_GSVO_INTRO, **names)]
    if event['stage'] == 'isvo':
        return [S1_ISVO_INTRO]
    return [fill(S1_TASK3_INTRO, **names)]


# ---- Study 5 (Instruction Materials.pdf, pp. 17-22). {K}: task number; {IN}/{OUT}: own and other group.
S5_WELCOME = """Welcome
Thank you for showing interest in this study "Behavior Within and Between Groups", which is conducted in the context of a research project by Dr. Robert Böhm (University of Vienna), Dr. Dr. Hannes Rusch (Maastricht University), and Dr. Isabel Thielmann (Max Planck Institute Freiburg, Germany).
Before you start, please read the following instructions carefully!
The study consists of multiple parts in which you will make decisions regarding the distribution of points between yourself and other participants.
Completion of the study will take about 10 minutes. Please complete the study in one go and avoid any disturbances or interruptions while you are working on the study. Note that your data will be kept confidential and anonymously.
You will receive a fee of $1.50 for completing this study. Additionally, we will randomly select 100 participants (i.e., every fifth person) to receive a bonus payment of up to $4.20 in addition to the usual fee. The bonus payment depends on your own decisions as well as the decisions of other participants in this study (see information during the study). The money will be transferred via your Prolific account.
The study does not assess any personal data or any information that could reasonably be linked to you or used to identify you.
To ensure documentation of scientific work, the fully anonymized data from this study will be stored indefinitely following publication of our findings. Data on all experimental and measured variables will be shared publicly on servers based in the European Union (e.g., on the Open Science Framework).
Attention: Please do not click “back” or “refresh” in your browser because this can result in data loss. Also, we kindly ask you not to use a smartphone or tablet to complete the study. Thank you very much for your cooperation!
Please click “next” to begin with the study."""
S5_FIRST = 'Please read the following instructions carefully. You can earn real money!'
S5_REPEAT = 'Please read the following instructions carefully. They are different from the previous ones!\nYou can earn real money again.'
S5_GSVO_INTRO = """Decision task {K}
{OPENING}
For the following tasks, your group identification with some of the groups you identify with will be relevant. You will be randomly assigned to two other persons of whom one is a member of one of the groups you identify with and the other is a member of another group. You do not know the persons and you will also not knowingly meet them.
There is one allocator and two recipients. You will make 6 decisions in the role of the allocator.
The allocator is asked to distribute points between the two recipients. Hence, your task in each of the following 6 trials is to indicate which distribution of points you prefer most. There is no right or wrong answer; only your personal preference counts.
For example, this is how the following task could look like if you were to assign points between a member of your group US citizens versus a member of the other group UK citizens:
In this example, the check on the scale indicates that the member of your group US citizens would receive 50 points whereas the member of the other group UK citizens would receive 40 points. Your choice as an allocator hence influences the amount of points both persons receive.
The points are worth real money. In particular: 10 points = $0.10.
At the end of the study, one decision of the allocator will be randomly selected and be relevant for payment of the recipients, but you will not know which one. We do this, because we want you to treat every decision as if it was the only one that you make in this set of tasks. It will also be randomly determined whether you will act as the allocator or as one of the recipients for payment. The allocator receives a fixed payoff of $1.00, independent of his or her allocation.
If you have read and understood the instructions, please click “next” to learn about the relevant group identification for the first task."""
S5_ISVO_INTRO = """Decision task {K}
{OPENING}
For the following tasks, your group identification with some of the groups you identify with will be relevant and serve as your group membership. You will be randomly assigned to another person who is a member of your group and whom we will simply call the “other” in what follows. You do not know this person and you will not knowingly meet him or her.
There is a sender and a recipient. You are asked to make 6 decisions as a sender.
The sender can distribute points between themselves and the recipient. Hence, your task in each of the following 6 trials is to indicate which distribution of points you prefer most. There is no right or wrong answer – only your personal preference counts.
For example, this is how the following task could look like if you were to assign points between you, as a member of your group US citizens versus another member of your group US citizens:
In this example you are both members of the group US citizens and the check mark on the scale indicates that you (as sender) would obtain 50 points whereas the other (as recipient) would obtain 40 points. Your choice as a sender does hence influence the amount of points you and the other receive.
The points you are distributing are worth real money. In particular: 10 points = $0.10.
For payment, you will be randomly assigned to either the role of the sender or the recipient after the study has been completed. That is, one randomly chosen decision of a sender in each dyad will be relevant for payment of the sender and the recipient, but you will not know which one. We do this, because we want you to treat every decision as if it was the only one that you make in this set of tasks.
If you have read and understood the instructions, please click “next” to begin with the first trial."""
S5_SECOND = """Decision task {K}
The following decision task is almost identical to the previous one. The only difference concerns the group identification that is relevant for the task:"""
S5_GSVO_GROUP = """For this decision task, your group identification with the group {IN} will be relevant and serve as your group membership. Therefore, you act as a member of the group {IN}. The participants identifying with the group {OUT} are in the other group.
Your group membership will be indicated as follows:
= {IN} (your group)
= {OUT} (other group)
If you have read and understood the instructions, please click “next” to begin with the first trial."""
S5_ISVO_GROUP = """For this decision task, your group identification with the group {IN} will be relevant and serve as your group membership. Therefore, you act as a member of the group {IN}. The other person also is a member of this group.
Your group membership will be indicated as follows:
= {IN} (your group)
If you have read and understood the instructions, please click “next” to begin with the first trial."""
S5_TRIAL = """Decision task {K}
Decision {J} of 6
Which distribution of points do you prefer? Please mark the corresponding position on the scale to select the distribution of your choice."""
# Group names as the materials print them; the pair of each group.
GROUP_NAME = {'GENDER.WOMEN': 'Females', 'GENDER.MEN': 'Males', 'POLITICS.DEMOCRATS': 'Democrats',
              'POLITICS.REPUBLICANS': 'Republicans', 'DIET.NOMEAT': 'No meat-eaters', 'DIET.MEAT': 'Meat-eaters',
              'ABORTION.PROCHOICE': 'Pro-choice', 'ABORTION.PROLIFE': 'Pro-life',
              'RELIGION.CHRISTIANS': 'Christians', 'RELIGION.MUSLIMS': 'Muslims'}
PAIR = {'Females': 'Males', 'Democrats': 'Republicans', 'No meat-eaters': 'Meat-eaters', 'Pro-choice': 'Pro-life',
        'Christians': 'Muslims'}
PAIR.update({b: a for a, b in list(PAIR.items())})


def fill(template, **values):
    for key, value in values.items():
        template = template.replace('{' + key + '}', str(value))
    return template


def svo_question(kind, item, own, k, j):
    """The slider screen; the nine allocations are written out because the scale is a picture."""
    top, bottom = (('Member of your group ' + own + ' receives', 'Member of the other group ' + PAIR[own] +
                    ' receives') if kind == 'gsvo' else ('You receive', 'The other receives'))
    options = ', '.join(f'{a}/{b}' for a, b in SVO_ITEMS[item - 1])
    return fill(S5_TRIAL, K=k, J=j) + f'\nOptions ({top} / {bottom}): {options}.'


def party(rows):
    return PARTY[rows[0]['political_party']]


def s3_text(template, rows):
    own, other = party(rows)
    return fill(template, OWN=own, OTHER=other)


def s3_sentence(row):
    values = shared.parts(row['response']).values()
    return ' '.join(text.format(shared.mark(v)) for text, v in zip(S3_OPTIONS, values))


def s3_svo_question(kind, item, own, other, k):
    """A Study 3 slider screen; the nine allocations are written out with the slider's row labels, because the scale
    is a picture (its labels read "You reveive" / "Other reveives" on some sliders; spelled correctly here)."""
    top, bottom = (('Member of your group ' + own + ' receives', 'Member of other group ' + other + ' receives')
                   if kind == 'gsvo' else ('You receive', 'Other receives'))
    options = ', '.join(f'{a}/{b}' for a, b in SVO_ITEMS[item - 1])
    return fill(S3_TRIAL, K=k, J=item) + f'\nOptions ({top} / {bottom}): {options}.'


def s3_before(event, previous, rows):
    """The task instructions before the first slider of each task, and the two screens before decision task 3."""
    if event['stage'] == 'allocation':
        return [s3_text(S3_TASK, rows), s3_text(S3_RULES, rows)]
    if event['round'] != '1':
        return []
    k = event['game']
    second = k == '2'
    if event['stage'] == 'gsvo':
        return [s3_text(fill(S3_GSVO_INTRO, K=k, SECOND=S3_GSVO_SECOND if second else ''), rows)]
    both = S3_ISVO_BOTH if event['treatment'] == 'in-group partner' else ''
    return [s3_text(fill(S3_ISVO_INTRO, K=k, BOTH=both, SECOND=S3_ISVO_SECOND if second else ''), rows)]


def s2_names(rows_or_fan):
    """The clubs from the fan key, or from partner_type (partner_1_type_1 = the participant's own club)."""
    if isinstance(rows_or_fan, str):
        fan = rows_or_fan
    else:
        own = next(shared.parts(r['partner_type'])['partner_1_type_1'] for r in rows_or_fan if r.get('partner_type'))
        fan = next(key for key, (_, short) in CLUB.items() if short == own)
    (group_l, group), (other_l, other) = CLUB[fan], CLUB[OTHER_CLUB[fan]]
    return dict(GROUP_L=group_l, GROUP=group, OTHER_L=other_l, OTHER=other)


def s2_svo_question(kind, item, fan, k):
    """A Study 2 slider screen; the nine allocations are written out because the scale is a picture (row labels ours)."""
    names = s2_names(fan)
    top, bottom = ((f"Mitglied der {names['GROUP']} Fans erhält", f"Mitglied der {names['OTHER']} Fans erhält")
                   if kind == 'gsvo' else ('Sie erhalten', 'Der/Die Andere erhält'))
    options = ', '.join(f'{a}/{b}' for a, b in SVO_ITEMS[item - 1])
    return fill(S2_TRIAL, K=k, J=item) + f'\nOptionen ({top} / {bottom}): {options}.'


def s2_before(event, previous, rows):
    names = s2_names(rows)
    if event['stage'] == 'allocation':
        return [fill(S2_TASK, **names), fill(S2_RULES, **names)]
    if event['round'] != '1':
        return []
    k = event['game']
    if event['stage'] == 'gsvo':
        middle = S2_GSVO_FIRST if k == '1' else fill(S2_GSVO_SECOND, **names)
        decided = 'ausgewählt' if k == '1' else 'entschieden'
        return [fill(S2_GROUP, **names), fill(S2_GSVO_INTRO, K=k, MIDDLE=middle, DECIDED=decided, **names)]
    middle = S2_ISVO_FIRST if k == '1' else S2_ISVO_SECOND
    return [fill(S2_ISVO_INTRO, K=k, MIDDLE=middle)]


def s2_sentence(row):
    values = shared.parts(row['response']).values()
    return ' '.join(text.format(shared.mark(v)) for text, v in zip(S2_OPTIONS, values))


def s5_before(event, previous, rows):
    if event['round'] != '1':
        return []
    k = int(event['game'])
    own = shared.parts(event['partner_type'])['partner_1_type_1' if event['stage'] == 'gsvo' else 'type_1']
    first_of_kind = previous is None or previous['stage'] != event['stage']
    gsvo = event['stage'] == 'gsvo'
    group = fill(S5_GSVO_GROUP if gsvo else S5_ISVO_GROUP, IN=own, OUT=PAIR[own])
    if not first_of_kind:   # one screen: "almost identical" and the group
        return [fill(S5_SECOND, K=k) + '\n' + group]
    opening = S5_FIRST if previous is None or previous['stage'] not in ('gsvo', 'isvo') else S5_REPEAT
    return [fill(S5_GSVO_INTRO if gsvo else S5_ISVO_INTRO, K=k, OPENING=opening), f'Decision task {k}\n' + group]


def validate(rows):
    responses = [r for r in rows if r['response_order']]
    if rows[0]['participant_id'].startswith('BG1_'):
        if [r['stage'] for r in responses] != ['gsvo'] * 6 + ['isvo'] * 6 + ['orientation'] * 10:
            raise ValueError('Six group and six individual SVO sliders, then ten orientation items')
        return
    if rows[0]['participant_id'].startswith('BG2_'):
        stages = [r['stage'] for r in responses]
        if stages not in (['isvo'] * 6 + ['gsvo'] * 6 + ['allocation'], ['gsvo'] * 6 + ['isvo'] * 6 + ['allocation']):
            raise ValueError('Six individual and six group SVO sliders, one kind first, then the intergroup game')
        if sum(map(int, shared.parts(responses[-1]['response']).values())) != 10:
            raise ValueError('One split of 10 points')
        return
    if rows[0]['participant_id'].startswith('BG3_'):
        stages = [r['stage'] for r in responses]
        if stages not in (['isvo'] * 6 + ['gsvo'] * 6 + ['allocation'], ['gsvo'] * 6 + ['isvo'] * 6 + ['allocation']):
            raise ValueError('Six individual and six group SVO sliders, one kind first, then the intergroup game')
        if sum(map(int, shared.parts(responses[-1]['response']).values())) != 10:
            raise ValueError('One split of 10 points')
        return
    stages = [r['stage'] for r in responses]
    if stages not in (['gsvo'] * 12 + ['isvo'] * 12, ['isvo'] * 12 + ['gsvo'] * 12):
        raise ValueError('Twelve group SVO items and twelve individual SVO items, one kind first')


def metadata(rows):
    if rows[0]['participant_id'].startswith('BG1_'):
        field = s1_field(rows)
        out = {'session_designation': 'Study 1, first wave: group and individual SVO sliders, then ten items '
                                      'between the two fields of study',
               'text_contents': 'welcome and registration text, welcome back, the field the participant named, the '
                                'payment page, the group page and decision tasks 1-3 (each with its instructions and '
                                'slider choices)',
               'language': 'de', 'incentive_type': 'real (1 in 3 paid a bonus, about 9 Euro on average)',
               'economic_choices': 22, 'supervised_targets': 'the 12 SVO slider choices and the 10 task-3 choices',
               'omissions': ['the e-mail confirmation pages, consent, anonymous code and personal information pages',
                             'the four identification items on the field page',
                             'the pictures (example sliders and slider scales)',
                             'the questionnaires after decision task 3 (HEXACO-60, social dominance, group '
                             'authoritarianism, identification with all humanity) and the seriousness checks',
                             'the second wave two weeks later (no screens available) and the coin version',
                             'navigation lines (\'Um fortzufahren, wählen Sie bitte "weiter".\', \'Wenn Sie die '
                             'Instruktionen gelesen und verstanden haben, wählen Sie bitte "weiter" ...\')'],
               'worded_by_us': ['each slider\'s allocations, written "Optionen (oben / unten): 85/85, ..." with the '
                                'row labels of the slider picture',
                                '"Sie wählen <<oben/unten>>." for each slider'],
               'corrections': ['"bekommen für Ihre Teilnahme" -> "für ihre Teilnahme"',
                               '"Es gibt Sender und einen Empfänger" -> "Es gibt einen Sender und einen Empfänger"',
                               'a full stop added after "50 Punkte = 1,00 Euro" on the payment page'],
               'item_order': 'the items of each task in the order of the screenshots (standard order 1-6 for the '
                             'SVO sliders)',
               'task_order': 'group SVO first (the only order the screenshots show)',
               'task3_coding': 'the authors code each task-3 choice by the orientation it stands for (sevenO1-10); '
                               'each orientation is one of the seven allocations of the item',
               'data_redistribution_permission': 'OSF project rg6vy (public; no license stated)'}
        if field == 'engineering':
            out['assumed'] = ('GROUP NAMES ASSUMED: the screenshots show the version for a business (SOWI) student; '
                              'for an engineering (ING) student the two fields are swapped, as the Study 2 survey '
                              'does with placeholders')
        return out
    if rows[0]['participant_id'].startswith('BG2_'):
        first = [r for r in rows if r['response_order']][0]['stage']
        return {'session_designation': 'Study 2: individual and group SVO sliders, then the intergroup game (football '
                                       'fans)',
                'text_contents': 'welcome, the fan club the participant named, the payment page, decision tasks 1 and '
                                 '2 (each with its instructions and six slider choices; the group page before the group '
                                 'SVO) and decision task 3 (instructions, rules and the allocation)',
                'language': 'de', 'incentive_type': 'real (30 of about 180 paid, up to 35 Euro)',
                'economic_choices': 13,
                'supervised_targets': 'the 12 slider choices; points kept and invested in the project',
                'omissions': ['consent, preparation and personal information pages',
                              'the four identification items on the fan page',
                              'the pictures (club logos, the example sliders and the slider scales)',
                              'the three comprehension questions before decision task 3 and the "Umrechnung der Punkte '
                              'einblenden" box', 'the e-mail and comments page and the end page',
                              'navigation lines (\'Bitte wählen Sie "Weiter"\', \'Wenn Sie die Instruktionen gelesen '
                              'und verstanden haben, wählen Sie bitte "weiter" ...\')'],
                'worded_by_us': ['the overview tables are written as rows with " | " between the columns',
                                 'each slider\'s nine allocations, written "Optionen (oben / unten): 85/85, ..." with '
                                 'row labels of our own (the slider pictures are not in the print view)',
                                 '"Sie wählen <<oben/unten>>." for each slider',
                                 'the second-person form of the entry labels ("Ich behalte [ ] Punkte für mich '
                                 'selbst." -> "Sie behalten <<5>> Punkte für sich selbst.")'],
                'corrections': ['"sich selbt" -> "sich selbst"', '"ins Projekt investieren Punkt" -> "ins Projekt '
                                'investierten Punkt"', 'full stops added at the end of the rules bullets'],
                'item_order': 'the six items of each slider task in the standard order 1-6, the same for everyone '
                              '(fixed in the survey)',
                'task_order': 'individual SVO first' if first == 'isvo' else 'group SVO first',
                'data_redistribution_permission': 'OSF project rg6vy (public; no license stated)'}
    if rows[0]['participant_id'].startswith('BG3_'):
        first = [r for r in rows if r['response_order']][0]['stage']
        return {'session_designation': 'Study 3: individual and group SVO sliders, then the intergroup game',
                'text_contents': 'welcome, group assignment, decision tasks 1 and 2 (each with its instructions and six '
                                 'slider choices) and decision task 3 (instructions, rules and the allocation)',
                'language': 'en', 'incentive_type': 'real (1 in 3 paid a bonus on Prolific)', 'economic_choices': 13,
                'supervised_targets': 'the 12 slider choices; points kept, invested in Project A and in Project B',
                'omissions': ['consent and personal information pages',
                              'the pictures (party symbols, the example sliders and the slider scales)',
                              'the three comprehension questions before decision task 3 and the "display conversion '
                              'of points" box shown with them', 'the identification items and checks at the end'],
                'worded_by_us': ['the overview tables are written as rows with " | " between the columns',
                                 'each slider\'s nine allocations, written "Options (top row / bottom row): 85/85, ..." '
                                 'with the row labels of the slider picture ("You reveive" on some pictures spelled '
                                 '"You receive")',
                                 '"You choose <<top/bottom>>." for each slider',
                                 'the response sentence of decision task 3, the second-person form of the entry labels '
                                 '("I keep [ ] points for myself." -> "You keep <<5>> points for yourself.")'],
                'item_order': 'the six items of each slider task in the standard order 1-6, the same for everyone '
                              '(fixed in the survey file)',
                'task_order': 'individual SVO first' if first == 'isvo' else 'group SVO first',
                'data_redistribution_permission': 'OSF project rg6vy (public; no license stated)'}
    return {'session_designation': 'Study 5: four SVO slider tasks with groups the participant identifies with',
            'text_contents': 'welcome, then for each of four tasks its instructions, the group it is about and six '
                             'slider choices',
            'language': 'en', 'incentive_type': 'real (1 in 5 paid a bonus on Prolific)', 'economic_choices': 24,
            'supervised_targets': 'the 24 slider choices',
            'omissions': ['consent and personal details pages', 'the group identification questions and the two '
                          'group ranking pages that chose the groups', 'the pictures (example slider, group symbols, '
                          'the slider scales)', 'the bucket task and the end pages'],
            'worded_by_us': ['each slider\'s nine allocations, written "Options (top row / bottom row): 85/85, ..."',
                             '"You choose <<top/bottom>>." for each slider'],
            'item_order': 'the six items of each task in the standard order 1-6, the same for everyone (confirmed '
                          'by the authors)',
            'task_order': ('group SVO first' if [r for r in rows if r['response_order']][0]['stage'] == 'gsvo'
                           else 'individual SVO first'),
            'data_redistribution_permission': 'OSF project rg6vy (public; no license stated)'}


# Rule 5 (structure): "Decision task N" (on every screen of the task) is printed once, as "Part N"; the rules
# page's own title is left out.
HEADINGS = [(r'Decision [tT]ask (\d)', r'Part \1'), (r'Rules (?:of|for) [dD]ecision [tT]ask \d', None),
            (r'Please click “next” to begin with the study\.', None)]   # page navigation (rule 5)


# Study 2: "Entscheidungsaufgabe N" is printed once, as "Teil N"; the rules page's own title is left out.
HEADINGS_DE = [(r'Entscheidungsaufgabe (\d)', r'Teil \1'), (r'Regeln für Entscheidungsaufgabe \d', None)]


def study(rows):
    if rows[0]['participant_id'].startswith('BG1_'):
        return shared.Study(
            experiment=EXPERIMENT, headings=HEADINGS_DE,
            preamble=lambda rows: [S1_WELCOME, S1_BACK, fill(S1_FIELD_PAGE, **s1_names(s1_field(rows))),
                                   S1_INCENTIVE], before=s1_before,
            sentences={s: (lambda r: f"Sie wählen {shared.mark(r['response'])}.") for s in
                       ('gsvo', 'isvo', 'orientation')},
            validate=validate, metadata=metadata)
    if rows[0]['participant_id'].startswith('BG2_'):
        return shared.Study(
            experiment=EXPERIMENT, headings=HEADINGS_DE,
            preamble=lambda rows: [S2_WELCOME, fill(S2_FAN, **s2_names(rows)), S2_INCENTIVE], before=s2_before,
            sentences={'allocation': s2_sentence, 'gsvo': lambda r: f"Sie wählen {shared.mark(r['response'])}.",
                       'isvo': lambda r: f"Sie wählen {shared.mark(r['response'])}."},
            question_sep={'allocation': '\n\n'}, validate=validate, metadata=metadata)
    if rows[0]['participant_id'].startswith('BG3_'):
        return shared.Study(
            experiment=EXPERIMENT, headings=HEADINGS,
            preamble=lambda rows: [S3_WELCOME, s3_text(S3_GROUP, rows)], before=s3_before,
            sentences={'allocation': s3_sentence, 'gsvo': lambda r: f"You choose {shared.mark(r['response'])}.",
                       'isvo': lambda r: f"You choose {shared.mark(r['response'])}."},
            question_sep={'allocation': '\n\n'}, validate=validate, metadata=metadata)
    return shared.Study(experiment=EXPERIMENT, headings=HEADINGS, preamble=lambda rows: [S5_WELCOME], before=s5_before,
                        sentences={s: (lambda r: f"You choose {shared.mark(r['response'])}.") for s in
                                   ('gsvo', 'isvo')},
                        validate=validate, metadata=metadata)


def build_records():
    records = []
    for exp in ('exp1', 'exp2', 'exp3', 'exp4'):
        records += shared.build(HERE / 'processed_data' / f'{exp}.csv', study)
    return records


def generate():
    return shared.write_zip(HERE, build_records())

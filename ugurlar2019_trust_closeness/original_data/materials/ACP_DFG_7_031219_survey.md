# ACP_DFG_7_031219

Source: Qualtrics export (ACP_DFG_7_031219.qsf), extracted 99 survey items. Survey status in export: Inactive. Created 2025-01-12 04:43:05.

### Block: Consent

**consent** (MC/SAVR)

> CONSENT TO PARTICIPATE IN RESEARCH
>
> You are invited to participate in a research project conducted by Ann-Christin Posten and Pinar Ugurlar, University of Cologne. This form describes the project and what you may expect if you decide to participate.
>
> This study will ask you allocate imaginary resouces between yourself and another person. The study involves several trials of the allocation game following further questions about your decisions. 
>
> Please complete this study on your own time, when you are not rushed, in a quiet place. It will take about 5-7 minutes to complete. For your participation in this study, you will receive an Amazon payment of $0.75. The risks to participating are no greater than those encountered in everyday life. Your participation in this project is entirely voluntary. You may refuse to participate or withdraw at any time (for whatever reason).
>
> All personal data will be treated as strictly confidential. To allow scientific transparency, anonymized data of this research may be shared with third parties. The submission of responses will be taken as permission to use these in research analysis and in resulting publications. Submitted answers cannot be deleted.
>
> The investigators will answer any questions or concerns you have. If you have additional questions or concerns at any time, you may contact the researcher, by e-mail at pinar.ugurlar@uni-koeln.de.
>
> I have read, understood the above consent form and desire of my own free will to participate in this study.

Choices: 1=Yes, I would like to take part in this study and confirm that I AM A US RESIDENT, and I am 18 and older. | 2=No, I would not like to participate or am ineligible.

### Randomizer: show 1 of 3 (evenly present: True)

#### Embedded data: closeness=1

#### Embedded data: closeness=2

#### Embedded data: closeness=3

### Block: Trust Game Description

**game_description** (DB/TB)

> In this experiment you will be paired with another person. Please keep in mind that this is an hypothetical decision task. We ask you to imagine that your decisions will affect your as well as the other participant's outcome. 
>
> One person is Participant A, the other is Participant B. 
>
> You are Participant B.
>
> Every Participant A and Participant B gets $6 as initial endowments. Participant A will have the opportunity to send some, all, or none of their initial endowments to Participant B. Each dollar sent to Participant B will be tripled. For example, if Participant A sends $2, then Participant will receive $6, which is $2 x 3. If Participant A sends all of her or his initial endowments which is $6, then Participant B receives $18. 
>
> Participant B will then decide how much money to send back to Participant A and how much to keep. This may thus be an amount between 0 and possibly $18. Because Participant B does not yet know, which amount Participant A will send, Participant B can define the amount for every possible amount Participant A could have sent.
>
> Please keep in mind: The amount Participant A sends to Participant B will be tripled by us. That means for payment:
>
> payment of Participant A = $6 - transfer amount of Participant A + transfer amount of Participant B
>
> payment of Participant B = 3* transfer amount of Participant A - transfer amount of Participant B
>
> Please take your time and ensure that you understand this instruction. On the next page you will be asked to provide your decision. All decisions and payments are confidential. No other participant will get to know how much you will be payed and nobody will know which participant was allocated to her or him, not during the study and not afterwards.
>
> Participant A and Participant B will see one of the the following screens:

**Q39** (DB/GRB)

> cizgi.jpg

**Q231** (TE/SL)

> Please fill out, if you are Participant A:
>
> Among $6, I send Participant B:

**Q40** (DB/GRB)

> cizgi.jpg

**Q232** (TE/FORM)

> Please fill out, if you are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participant A sends $1 to me, I will send back ($0 - $3): | 3=If Participant A sends $2 to me, I will send back ($0 - $6): | 4=If Participant A sends $3 to me, I will send back ($0 - $9): | 5=If Participant A sends $4 to me, I will send back ($0 - $12): | 6=If Participant A sends $5 to me, I will send back ($0 - $15): | 7=If Participant A sends $6 to me, I will send back ($0 - $18):

### Block: social groups definition

**Q95** (DB/GRB)

> similar people.png

Display logic: If closeness Is Equal to 2

**Q94** (TE/FORM)

> Before the game, please think of five things that could make Participant A, the other player, someone very similar to you. 
> Take your time to find five potential similarities. 
>
> Participant A is:

Choices: 1=1 | 2=2 | 3=3 | 4=4 | 5=5

Display logic: If closeness Is Equal to 2

**Q97** (DB/GRB)

> dissimilar poeple.png

Display logic: If closeness Is Equal to 3

**Q96** (TE/FORM)

> Before the game, please think of five things that could make Participant A, the other player, someone very different than you.
> Take your time to find five potential differences.
>
> Participant A is:

Choices: 1=1 | 2=2 | 3=3 | 4=4 | 5=5

Display logic: If closeness Is Equal to 3

**Q98** (DB/TB)

> Please think of Participant A while responding to the following allocation decisions.

Display logic: If closeness Is Equal to 2 And closeness Is Equal to 3

### Block: Social groups intro

**close_initial** (DB/TB)

> You are Participant B.
>
> You will play several rounds of the allocation game with another person who will be Participant A.
>
> You will be always the Participant B and you can send some, all, or none of the amount you have to Participant A.

### Randomizer: show 6 of 6 (evenly present: True)

#### Block: outgroup_1

**outgroup_1** (TE/FORM)

> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participant A sends $1 to me, I will send back ($0 - $3):

#### Block: outgroup_2

**outgroup_2** (TE/FORM)

> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participant A sends $2 to me, I will send back ($0 - $6):

#### Block: outgroup_3

**outgroup_3** (TE/FORM)

> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participant A sends $3 to me, I will send back ($0 - $9):

#### Block: outgroup_4

**outgroup_4** (TE/FORM)

> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participants A sends $4 to me, I will send back ($0 - $12):

#### Block: outgroup_5

**outgroup_5** (TE/FORM)

> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participant A sends $5 to me, I will send back ($0 - $15):

#### Block: outgroup_6

**outgroup_6** (TE/FORM)

> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participant A sends $6 to me, I will send back ($0 - $18):

### Block: Manipulation Check All

**Closeness manipulati** (Matrix/Likert)

> In the scale below, please rate to what extent you feel close to Participant A:

Choices: 8=Participant A is

Scale: 1=1. Not close at all | 2=2 | 3=3 | 4=4 | 5=5 | 6=6 | 7=7 | 8=8 | 9=9 | 10=10. Very close

### Block: Expected

**expected** (Matrix/Likert)

> What do you think each person will send to you in reality?

Choices: 8=Participant A would send me:

Scale: 1=$1 | 2=$2 | 3=$3 | 4=$4 | 5=$5 | 6=$6

### Block: Attitude

**Q44** (Matrix/Likert)

> How much would you send to the Participant A if you were the one who sends first?

Choices: 8=I would send:

Scale: 1=$1 | 2=$2 | 3=$3 | 4=$4 | 5=$5 | 6=$6

### Block: Demographics

**Device** (MC/SAVR)

> To conclude, please answer these final questions:
>
> Which kind of device did you use while participating in this study?

Choices: 1=Smartphone | 2=Tablet | 3=Laptop | 4=Computer

**Navigate** (MC/SAVR)

> How did you navigate among choices?

Choices: 1=By touchpad | 2=By mouse | 3=Other

**Edu** (MC/SAVR)

> What is the highest level of education you have attained?

Choices: 1=Some high school | 2=High school degree | 3=Some college | 4=Bachelor's degree | 5=Master's degree | 6=PhD

**Gender** (MC/SAVR)

> What is your gender?

Choices: 1=Male | 2=Female | 3=Other

**Age** (TE/SL)

> What is your age?

**Native** (MC/SAVR)

> Is English your native language?

Choices: 1=Yes | 2=No

**Open** (TE/ESTB)

> Is there anything else you would like us to know?
>
> If yes, please write your comments down below.

*[page break]*

**Q223** (MC/SAVR)

> It is vital to our study that we only include responses from people that devoted their full attention to this study. Otherwise, years of effort (the researchers’ and the time of other participants) could be wasted. You will receive your compensation no matter what, however, please tell us how much effort you put forth towards this study.
>
> I put forth ____ effort towards this study.

Choices: 1=almost no | 2=very little | 3=some | 4=quite a bit | 5=a lot of

**Q224** (MC/SAVR)

> Also, often there are several distractions present during studies (other people, TV, music, etc.). Please indicate how much attention you paid to this study. Again, you will receive your compensation no matter what. We appreciate your honesty!
>
> I gave this study ___ attention.

Choices: 1=almost no | 2=very little of my | 3=some of my | 4=most of my | 5=my full

**Q225** (MC/SAVR)

> In your honest opinion, should we use your data in our analyses?
> (Again your response will not affect your compensation.)

Choices: 1=yes | 2=no

## Not shown to participants: items in Trash or in blocks outside the survey flow (kept for reference)

**Q40** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**immediate kin** (TE/FORM)

> You are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $1 to me, I will send back ($0 - $3): | 3=If my immediate kin sends $2 to me, I will send back ($0 - $6): | 4=If my immediate kin sends $3 to me, I will send back ($0 - $9): | 5=If my immediate kin sends $4 to me, I will send back ($0 - $12): | 6=If my immediate kin sends $5 to me, I will send back ($0 - $15): | 7=If my immediate kin sends $6 to me, I will send back ($0 - $18):

**close friend** (TE/FORM)

> You are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what your close friend had sent to you.

Choices: 2=If my close friend sends $1 to me, I will send back ($0 - $3): | 3=If my close friend sends $2 to me, I will send back ($0 - $6): | 4=If my close friend sends $3 to me, I will send back ($0 - $9): | 5=If my close friend sends $4 to me, I will send back ($0 - $12): | 6=If my close friend sends $5 to me, I will send back ($0 - $15): | 7=If my close friend sends $6 to me, I will send back ($0 - $18):

**extended kin** (TE/FORM)

> You are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what your extended kin had sent to you.

Choices: 2=If my extended kin sends $1 to me, I will send back ($0 - $3): | 3=If my extended kin sends $2 to me, I will send back ($0 - $6): | 4=If my extended kin sends $3 to me, I will send back ($0 - $9): | 5=If my extended kin sends $4 to me, I will send back ($0 - $12): | 6=If my extended kin sends $5 to me, I will send back ($0 - $15): | 7=If my extended kin sends $6 to me, I will send back ($0 - $18):

**acquaintance** (TE/FORM)

> You are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what your acquaintance had sent to you.

Choices: 2=If my acquaintance sends $1 to me, I will send back ($0 - $3): | 3=If my acquaintance sends $2 to me, I will send back ($0 - $6): | 4=If my acquaintance sends $3 to me, I will send back ($0 - $9): | 5=If my acquaintance sends $4 to me, I will send back ($0 - $12): | 6=If my acquaintance sends $5 to me, I will send back ($0 - $15): | 7=If my acquaintance sends $6 to me, I will send back ($0 - $18):

**in-group** (TE/FORM)

> You are Participant B:
> Please remember, that you can at most sent back the tripled amount of what that person from your state had sent to you plus you.

Choices: 2=If the person from my state sends $1 to me, I will send back ($0 - $3): | 3=If the person from my state sends $2 to me, I will send back ($0 - $6): | 4=If the person from my state sends $3 to me, I will send back ($0 - $9): | 5=If the person from my state sends $4 to me, I will send back ($0 - $12): | 6=If the person from my state sends $5 to me, I will send back ($0 - $15): | 7=If the person from my state sends $6 to me, I will send back ($0 - $18):

**out-group** (TE/FORM)

> You are Participant B:
> Please remember, that you can at most sent back the tripled amount of what that person from another state had sent to you.

Choices: 2=If the person from another state sends $1 to me, I will send back ($0 - $3): | 3=If the person from another state sends $2 to me, I will send back ($0 - $6): | 4=If the person from another state sends $3 to me, I will send back ($0 - $9): | 5=If the person from another state sends $4 to me, I will send back ($0 - $12): | 6=If the person from another state sends $5 to me, I will send back ($0 - $15): | 7=If the person from another state sends $6 to me, I will send back ($0 - $18):

**Q41** (TE/SL)

> Participant A is someone you do not know. 
>
> Please take your time to imagine one of your immediate kin (mother, father, son, daughter, sister or brother) as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q42** (TE/SL)

> Participant A : Close friend
>
> In this round Participant A is a close friend. Please take your time to imagine one of your close friends as Participant A.
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q43** (TE/SL)

> Participant A : Extended kin
>
> In this round Participant A is an extended kin. Please take your time to imagine one of your extended kin as Participant A.
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q44** (TE/SL)

> Participant A : Acquaintance
>
> In this round Participant A is an acquaintance. Please take your time imagine to one of your acquaintances as Participant A.
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q45** (TE/SL)

> Participant A : A person from your state
>
> In this round Participant A is a person from your state. Please take your time imagine to a typical person from your state as Participant A.
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q46** (TE/SL)

> Participant A : A person from another state
>
> In this round Participant A is a person from another state. Please take your time to imagine a typical person from a distant state as Participant A.
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q45** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q46** (DB/TB)

> Please think of Participant A while responding to the following allocation decisions.

**Q47** (DB/TB)

> Please think of that close friend while responding the following allocation decisions.

**Q48** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q50** (DB/TB)

> Please think of that extended kin while responding the following allocation decisions.

**Q51** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q52** (DB/TB)

> Please think of that acquaintance while responding the following allocation decisions.

**Q53** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q54** (DB/TB)

> Please think of that person from your state while responding the following allocation decisions.

**Q55** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q56** (DB/TB)

> Please think of that person from another state while responding the following allocation decisions.

**Q57** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q45** (TE/FORM)

> You are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $1 to me, I will send back ($0 - $3): | 3=If my immediate kin sends $2 to me, I will send back ($0 - $6): | 4=If my immediate kin sends $3 to me, I will send back ($0 - $9): | 5=If my immediate kin sends $4 to me, I will send back ($0 - $12): | 6=If my immediate kin sends $5 to me, I will send back ($0 - $15): | 7=If my immediate kin sends $6 to me, I will send back ($0 - $18):

**Q46** (TE/FORM)

> You are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $1 to me, I will send back ($0 - $3): | 3=If my immediate kin sends $2 to me, I will send back ($0 - $6): | 4=If my immediate kin sends $3 to me, I will send back ($0 - $9): | 5=If my immediate kin sends $4 to me, I will send back ($0 - $12): | 6=If my immediate kin sends $5 to me, I will send back ($0 - $15): | 7=If my immediate kin sends $6 to me, I will send back ($0 - $18):

**Q47** (TE/FORM)

> You are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $1 to me, I will send back ($0 - $3): | 3=If my immediate kin sends $2 to me, I will send back ($0 - $6): | 4=If my immediate kin sends $3 to me, I will send back ($0 - $9): | 5=If my immediate kin sends $4 to me, I will send back ($0 - $12): | 6=If my immediate kin sends $5 to me, I will send back ($0 - $15): | 7=If my immediate kin sends $6 to me, I will send back ($0 - $18):

**Q48** (TE/FORM)

> You are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $1 to me, I will send back ($0 - $3): | 3=If my immediate kin sends $2 to me, I will send back ($0 - $6): | 4=If my immediate kin sends $3 to me, I will send back ($0 - $9): | 5=If my immediate kin sends $4 to me, I will send back ($0 - $12): | 6=If my immediate kin sends $5 to me, I will send back ($0 - $15): | 7=If my immediate kin sends $6 to me, I will send back ($0 - $18):

**immeadiate_2** (TE/FORM)

> Participant A : Immediate kin
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $2 to me, I will send back ($0 - $6):

**immediate_3** (TE/FORM)

> Participant A : Immediate kin
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $3 to me, I will send back ($0 - $9):

**immediate_6** (TE/FORM)

> Participant A : Immediate kin
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $6 to me, I will send back ($0 - $18):

**immediate_4** (TE/FORM)

> Participant A : Immediate kin
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $4 to me, I will send back ($0 - $12):

**immediate_5** (TE/FORM)

> Participant A : Immediate kin
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $5 to me, I will send back ($0 - $15):

**immediate_1** (TE/FORM)

> Participant A : Immediate kin
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $1 to me, I will send back ($0 - $3):

**Q55** (DB/TB)

> Click to write the question text

**Q56** (TE/SL)

> Participant A : Extended kin
>
> Please take your time to imagine one of your extended kin as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q57** (MC/SAVR)

> Click to write the question text

Choices: 1=Click to write Choice 1 | 2=Click to write Choice 2 | 3=Click to write Choice 3

**Q58** (TE/SL)

> Participant A : Close friend
>
> Please take your time to imagine one of your close friends as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q59** (TE/SL)

> Participant A : Acquiantance
>
> Please take your time to imagine one of your acquiantance as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q61** (TE/SL)

> Participant A : A person from another state
>
> Please take your time to imagine a typical person from a distant state as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q60** (TE/SL)

> Participant A : A person from your state
>
> Please take your time to imagine a typical person from your state as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**extended_1** (TE/FORM)

> Participant A : Extended kin
>
> Please remember, that you can at most sent back the tripled amount of what your extended kin had sent to you.

Choices: 2=If my extended kin sends $1 to me, I will send back ($0 - $3):

**extended_2** (TE/FORM)

> Participant A : Extended kin
>
> Please remember, that you can at most sent back the tripled amount of what your extended kin had sent to you.

Choices: 2=If my extended kin sends $2 to me, I will send back ($0 - $6):

**extended_3** (TE/FORM)

> Participant A : Extended kin
>
> Please remember, that you can at most sent back the tripled amount of what your extended kin had sent to you.

Choices: 2=If my extended kin sends $3 to me, I will send back ($0 - $9):

**extended_4** (TE/FORM)

> Participant A : Extended kin
>
> Please remember, that you can at most sent back the tripled amount of what your extended kin had sent to you.

Choices: 2=If my extended kin sends $4 to me, I will send back ($0 - $12):

**extended_5** (TE/FORM)

> Participant A : Extended kin
>
> Please remember, that you can at most sent back the tripled amount of what your extended kin had sent to you.

Choices: 2=If my extended kin sends $5 to me, I will send back ($0 - $15):

**extended_6** (TE/FORM)

> Participant A : Extended kin
>
> Please remember, that you can at most sent back the tripled amount of what your extended kin had sent to you.

Choices: 2=If my extended kin sends $6 to me, I will send back ($0 - $18):

**close_1** (TE/FORM)

> Participant A : Close friend
>
> Please remember, that you can at most sent back the tripled amount of what your close friend had sent to you.

Choices: 2=If my close friend sends $1 to me, I will send back ($0 - $3):

**close_2** (TE/FORM)

> Participant A : Close friend
>
> Please remember, that you can at most sent back the tripled amount of what your close friend had sent to you.

Choices: 2=If my close friend sends $2 to me, I will send back ($0 - $6):

**close_3** (TE/FORM)

> Participant A : Close friend
>
> Please remember, that you can at most sent back the tripled amount of what your close friend had sent to you.

Choices: 2=If my close friend sends $3 to me, I will send back ($0 - $9):

**close_4** (TE/FORM)

> Participant A : Close friend
>
> Please remember, that you can at most sent back the tripled amount of what your close friend had sent to you.

Choices: 2=If my close friend sends $4 to me, I will send back ($0 - $12):

**close_5** (TE/FORM)

> Participant A : Close friend
>
> Please remember, that you can at most sent back the tripled amount of what your close friend had sent to you.

Choices: 2=If my close friend sends $5 to me, I will send back ($0 - $15):

**close_6** (TE/FORM)

> Participant A : Close friend
>
> Please remember, that you can at most sent back the tripled amount of what your close friend had sent to you.

Choices: 2=If my close friend sends $6 to me, I will send back ($0 - $18):

**acq_1** (TE/FORM)

> Participant A : Acquiantance
>
> Please remember, that you can at most sent back the tripled amount of what your acquaintance had sent to you.

Choices: 2=If an acquaintance sends $1 to me, I will send back ($0 - $3):

**acq_2** (TE/FORM)

> Participant A : Acquiantance
>
> Please remember, that you can at most sent back the tripled amount of what your acquaintance had sent to you.

Choices: 2=If an acquaintance sends $2 to me, I will send back ($0 - $6):

**acq_3** (TE/FORM)

> Participant A : Acquiantance
>
> Please remember, that you can at most sent back the tripled amount of what your acquaintance had sent to you.

Choices: 2=If an acquaintance sends $3 to me, I will send back ($0 - $9):

**acq_4** (TE/FORM)

> Participant A : Acquiantance
>
> Please remember, that you can at most sent back the tripled amount of what your acquaintance had sent to you.

Choices: 2=If an acquaintance sends $4 to me, I will send back ($0 - $12):

**acq_5** (TE/FORM)

> Participant A : Acquiantance
>
> Please remember, that you can at most sent back the tripled amount of what your acquaintance had sent to you.

Choices: 2=If an acquaintance sends $5 to me, I will send back ($0 - $15):

**acq_6** (TE/FORM)

> Participant A : Acquiantance
>
> Please remember, that you can at most sent back the tripled amount of what your acquaintance had sent to you.

Choices: 2=If an acquaintance sends $6 to me, I will send back ($0 - $18):

**ingroup_1** (TE/FORM)

> Participant A : A person from your state
>
> Please remember, that you can at most sent back the tripled amount of what the person from your state had sent to you.

Choices: 2=If a person from my state sends $1 to me, I will send back ($0 - $3):

**ingroup_2** (TE/FORM)

> Participant A : A person from your state
>
> Please remember, that you can at most sent back the tripled amount of what the person from your state had sent to you.

Choices: 2=If a person from my state sends $2 to me, I will send back ($0 - $6):

**ingroup_3** (TE/FORM)

> Participant A : A person from your state
>
> Please remember, that you can at most sent back the tripled amount of what the person from your state had sent to you.

Choices: 2=If a person from my state sends $3 to me, I will send back ($0 - $9):

**ingroup_5** (TE/FORM)

> Participant A : A person from your state
>
> Please remember, that you can at most sent back the tripled amount of what the person from your state had sent to you.

Choices: 2=If a person from my state sends $5 to me, I will send back ($0 - $15):

**ingroup_4** (TE/FORM)

> Participant A : A person from your state
>
> Please remember, that you can at most sent back the tripled amount of what the person from your state had sent to you.

Choices: 2=If a person from my state sends $4 to me, I will send back ($0 - $12):

**ingroup_6** (TE/FORM)

> Participant A : A person from your state
>
> Please remember, that you can at most sent back the tripled amount of what the person from your state had sent to you.

Choices: 2=If my close friend sends $6 to me, I will send back ($0 - $18):

**Q92** (TE/SL)

> Participant A : A person from your state
>
> Please take your time to imagine a typical person from your state as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

**Q93** (TE/SL)

> Participant A : A person from another state
>
> Please take your time to imagine a typical person from a distant state as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.


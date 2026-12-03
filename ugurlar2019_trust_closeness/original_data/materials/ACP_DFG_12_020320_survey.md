# ACP_DFG_12_020320

Source: Qualtrics export (ACP_DFG_12_020320.qsf), extracted 159 survey items. Survey status in export: Inactive. Created 2025-01-12 04:47:04.

### Block: Consent

**consent** (MC/SAVR)

> CONSENT TO PARTICIPATE IN RESEARCH
>
> You are invited to participate in a research project conducted by Ann-Christin Posten and Pinar Ugurlar, University of Cologne. This form describes the project and what you may expect if you decide to participate.
>
> This study includes a brief problem solving task and several questions that ask you to state your thoughts in situations involving you and another person.
>
> Please complete this study on your own time, when you are not rushed, in a quiet place. It will take about 10 minutes to complete. For your participation in this study, you will receive an Amazon payment of $1.00. The risks to participating are no greater than those encountered in everyday life. Your participation in this project is entirely voluntary. You may refuse to participate or withdraw at any time (for whatever reason).
>
> All personal data will be treated as strictly confidential. To allow scientific transparency, anonymized data of this research may be shared with third parties. The submission of responses will be taken as permission to use these in research analysis and in resulting publications. Submitted answers cannot be deleted.
>
> The investigators will answer any questions or concerns you have. If you have additional questions or concerns at any time, you may contact the researcher, by e-mail at pinar.ugurlar@uni-koeln.de.
>
> I have read, understood the above consent form and desire of my own free will to participate in this study.

Choices: 1=Yes, I would like to take part in this study and confirm that I AM A US RESIDENT, and I am 18 and older. | 2=No, I would not like to participate or am ineligible.

### Randomizer: show 1 of 2 (evenly present: True)

#### Embedded data: game=1

#### Embedded data: game=2

### Randomizer: show 1 of 2 (evenly present: True)

#### Embedded data: close=1

#### Embedded data: close=2

### Branch if: If game Is Equal to 1

#### Block: Letter Search

**Q102** (DB/TB)

> Welcome to the study.
>
> We will first ask you to complete several rounds of a letter search task. Then, in the second part we will ask you to make some decisions about yourself and another person. These decisions will be related to the letter search task. 
>
> Please continue to start.

*[page break]*

**Q104** (DB/TB)

> Letter Search Task
>
> In the following texts, please identify the words that contain the letter "a". To do so, click on each word individually. If the word contains the letter "a" please select "yes", if not, select "no". Try to select the right option for each word until your time is up. 
>
> Please make sure to read the above instructions carefully and then continue for the first round. Keep in mind that you will have only a limited amount of time per round.

*[page break]*

**Q113** (DB/TB)

> Search "a"! 
>
> Please click on each word individually and respond:

**Q106** (HL/Text)

Choices: 46=1: “Migrant | 47=2: Mother,” | 48=3: Lange’s | 49=4: 1936 | 50=5: portrait | 51=6: of | 52=7: Florence | 53=8: Owens | 54=9: Thompson, | 55=10: whose | 56=11: identity | 57=12: wasn’t | 58=13: known | 59=14: for | 60=15: more | 61=16: than | 62=17: 40 | 63=18: years, | 64=19: shows | 65=20: the | 66=21: rag-shrouded | 67=22: torso | 68=23: and | 69=24: shining | 70=25: face | 71=26: of | 72=27: a | 73=28: handsome | 74=29: young | 75=30: woman.

Scale: 1=Yes | 2=No

**Q108** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

*[page break]*

**Q114** (DB/TB)

> Search "a"! 
>
> Please click on each word individually and respond:

**Q110** (HL/Text)

Choices: 46=1: She’s | 47=2: seated | 48=3: at | 49=4: a | 50=5: California | 51=6: campsite | 52=7: for | 53=8: migrant | 54=9: workers | 55=10: during | 6=11: the | 56=12: Great | 57=13: Depression, | 58=14: and | 59=15: yet | 60=16: she | 61=17: looks | 62=18: timeless. | 63=19: Her | 64=20: fingers | 65=21: lightly | 66=22: touch | 12=23: the | 67=24: corner | 68=25: of | 69=26: her | 70=27: mouth | 71=28: as | 72=29: she | 73=30: squints | 74=31: into | 22=32: the | 75=33: distance.

Scale: 1=Yes | 2=No

**Q112** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

### Block: closeness manipulation

**Q102** (DB/TB)

> We will ask you to make several decision about you and another person.
>
> Imagine that you have made a list of the 100 people closest to you in the world ranging from your dearest friend or relative at position #1 to a mere acquaintance at #100. The person at #1 would be someone you know well and is your closest friend or relative. The person at #100 might be someone you recognize and encounter but perhaps you only know their name.
>
> You do not have to physically create the list, just imagine that you have done so.
>
> Please write down the person's name initials who may be the #1 in your list in the field below and continue. 
>
>  #1:

Display logic: If close Is Equal to 1

**Q103** (DB/TB)

> We will ask you to make several decision about you and another person.
>
> Imagine that you have made a list of the 100 people closest to you in the world ranging from your dearest friend or relative at position #1 to a mere acquaintance at #100. The person at #1 would be someone you know well and is your closest friend or relative. The person at #100 might be someone you recognize and encounter but perhaps you only know their name.
>
> You do not have to physically create the list, just imagine that you have done so.
>
> Please write down the person's name initials who may be the #100 in your list in the field below and continue. 
>
>  #100:

Display logic: If close Is Equal to 2

**Q99** (TE/SL)

### Branch if: If game Is Equal to 1

#### Block: Trust Game-Time

**Q114** (DB/TB)

> In this part you will be paired with ${Q99}. Please keep in mind that this is an hypothetical decision task. We ask you to imagine that your decisions will affect your as well as ${Q99}'s outcome. 
>
> One person is Participant A, the other is Participant B. 
>
> You are Participant B.
>
> Every Participant A and Participant B has to complete 15 blocks of the Letter Search Task, which you have just practiced. Each blocks takes 1 minute to complete. Thus, it will take 15 minutes to complete the full rounds if every participant works alone. 
>
> Participant A will have the opportunity to invest her/his time to complete some, all, or none of Participant B's tasks. Each block that Participant A completes for Participant B will be tripled by us and reduced from Participant B's total amount of blocks to complete. For example, if Participant A completes 1 block of Participant B, then 3 blocks, which is 1 block X 3, will be reduced from Participant B. Thus, Participant B will save 3 minutes. If Participant A completes 5 blocks of Participant B, then all of Participant B's blocks, which 5 blocks X 3 = 15 blocks, will be reduced from Participant B, and Participant B will have no more tasks to complete. Thus, Participant B will save 15 minutes.
>
> Participant B will then decide how much they can invest in completing Participant A's tasks in return with their remaining time. This may thus be an amount between 0 block and possibly 5 blocks. Because Participant B does not yet know, which amount Participant A will send, Participant B can define the potential block for every possible amount Participant A could have helped.
>
> Please keep in mind: The amount of blocks Participant A helps to Participant B will be tripled by us. That means for number of blocks to be completed:
>
> number of blocks of Participant A = 15 blocks + blocks completed to help to Participant B - 3 * blocks completed by Participant B to help to Participant A
>
> number of blocks of Participant B = 15 blocks + blocks completed to help to Participant A - 3* blocks completed by Participant A to help to Participant B
>
> Please take your time and ensure that you understand this instruction. On the next page you will be asked to provide your decision. All decisions and payments are confidential. No other participant will get to know how much you will be payed and nobody will know which participant was allocated to her or him, not during the study and not afterwards.
>
> Participant A and Participant B will see screens such as these:

**Q116** (DB/GRB)

> cizgi.jpg

**Q118** (TE/SL)

> Please fill out, if you are Participant A:
>
> Among 5 blocks, I help Participant B (0 block - 5 blocks):

**Q120** (DB/GRB)

> cizgi.jpg

**Q122** (TE/FORM)

> Please fill out, if you are Participant B:
>
> Please remember, that you can at most complete 0 to 5 blocks of Participant A in return.
>
> In each of the following, how many blocks of Participant A will you complete?

Choices: 1=If Participant A completes 0 block of mine, in return, I will complete (0 block- 5 blocks): | 2=If Participant A invests 1 block of mine, in return, I will complete (0 block - 5 blocks): | 3=If Participant A helps 2 blocks of mine, in return, I will complete (0 block - 5 blocks): | 4=If Participant A helps 3 blocks of mine, in return, I will complete (0 block - 5 blocks): | 5=If Participant A helps 4 blocksof mine, in return, I will complete (0 block - 5 blocks): | 6=If Participant A helps 5 blocks of mine, in return, I will complete (0 block - 5 blocks):

### Branch if: If game Is Equal to 2

#### Block: Trust Game- Money

**Q135** (DB/TB)

> In this experiment you will be paired with ${Q99}. Please keep in mind that this is an hypothetical decision task. We ask you to imagine that your decisions will affect your as well as ${Q99}'s outcome. 
>
> One person is Participant A, the other is Participant B. 
>
> You are Participant B.
>
> Every Participant A and Participant B gets $5 as initial endowments. Participant A will have the opportunity to send some, all, or none of their initial endowments to Participant B. Each dollar sent to Participant B will be tripled. For example, if Participant A sends $2, then Participant will receive $6, which is $2 x 3. If Participant A sends all of her or his initial endowments which is $5, then Participant B receives $15. 
>
> Participant B will then decide how much money to send back to Participant A and how much to keep from their initial endowment. This may thus be an amount between 0 and possibly $5. 
>
> Please keep in mind: The amount Participant A sends to Participant B will be tripled by us. That means for payment:
>
> payment of Participant A = $5 - transfer amount of Participant A + 3*transfer amount of Participant B
>
> payment of Participant B = $5 + 3* transfer amount of Participant A - transfer amount of Participant B
>
> Please take your time and ensure that you understand this instruction. On the next page you will be asked to provide your decision. All decisions and payments are confidential. No other participant will get to know how much you will be payed and nobody will know which participant was allocated to her or him, not during the study and not afterwards.
>
> Participant A and Participant B will see one of the the following screens:

**Q137** (DB/GRB)

> cizgi.jpg

**Q139** (TE/SL)

> Please fill out, if you are Participant A:
>
> Among $5, I send Participant B:

**Q141** (DB/GRB)

> cizgi.jpg

**Q143** (TE/FORM)

> Please fill out, if you are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participant A sends $0 to me, I will send back ($0 - $5): | 3=If Participant A sends $1 to me, I will send back ($0 - $5): | 4=If Participant A sends $2 to me, I will send back ($0 - $5): | 5=If Participant A sends $3 to me, I will send back ($0 - $5): | 6=If Participant A sends $4 to me, I will send back ($0 - $5): | 7=If Participant A sends $5 to me, I will send back ($0 - $5):

### Block: text

**Q46** (DB/TB)

> We will present you several decisions that ${Q99} might have given. For each decision of ${Q99}, please indicate how much you would like to invest in completing ${Q99}'s tasks. 
>
> Please continue to start the task.

Display logic: If game Is Equal to 1

**Q158** (DB/TB)

> We will present you several decisions that ${Q99} might have given. For each decision of ${Q99}, please indicate how much you would like to send back to ${Q99}. 
>
> Please continue to start the task.

Display logic: If game Is Equal to 2

### Branch if: If game Is Equal to 1

#### Randomizer: show 6 of 6 (evenly present: True)

##### Block: time_1

**time_0** (TE/SL)

> If ${Q99} completes 0 block of mine, in return, I will complete 
> (0 block- 5 blocks) of ${Q99}:

Choices: 2=If ${Q99} completes 0 block of mine, in return, I will complete (0 block- 5 blocks):

##### Block: time_2

**time_1** (TE/SL)

> If ${Q99} completes 1 block of mine, in return, I will complete 
> (0 block- 5 blocks) of ${Q99}:

Choices: 2=If ${Q99} completes 1 block of mine, in return, I will complete (0 block- 5 blocks):

##### Block: time_3

**time_2** (TE/SL)

> If ${Q99} completes 2 blocks of mine, in return, I will complete 
> (0 block- 5 blocks) of ${Q99}:

Choices: 2=If ${Q99} completes 2 blocks of mine, in return, I will complete (0 block- 5 blocks):

##### Block: time_4

**time_3** (TE/SL)

> If ${Q99} completes 3 blocks of mine, in return, I will complete 
> (0 block- 5 blocks) of ${Q99}:

Choices: 2=If ${Q99} completes 3 blocks of mine, in return, I will complete (0 block- 5 blocks):

##### Block: time_5

**time_4** (TE/SL)

> If ${Q99} completes 4 blocks of mine, in return, I will complete 
> (0 block- 5 blocks) of ${Q99}:

Choices: 2=If ${Q99} completes 4 blocks of mine, in return, I will complete (0 block- 5 blocks):

##### Block: time_6

**time_5** (TE/SL)

> If ${Q99} completes 5 blocks of mine, in return, I will complete 
>
> (0 block- 5 blocks) of ${Q99}:

Choices: 2=If ${Q99} completes 5 blocks of mine, in return, I will complete (0 block- 5 blocks):

### Branch if: If game Is Equal to 2

#### Randomizer: show 6 of 6 (evenly present: True)

##### Block: money_1

**money_0** (TE/SL)

> If ${Q99} sends $0 to me, I will send back ($0 - $5):

##### Block: money_2

**money_1** (TE/SL)

> If ${Q99} sends $1 to me, I will send back ($0 - $5):

##### Block: money_3

**money_2** (TE/SL)

> If ${Q99} sends $2 to me, I will send back ($0 - $5):

##### Block: money_4

**money_3** (TE/SL)

> If ${Q99} sends $3 to me, I will send back ($0 - $5):

##### Block: money_5

**money_4** (TE/SL)

> If ${Q99} sends $4 to me, I will send back ($0 - $5):

##### Block: money_6

**money_5** (TE/SL)

> If ${Q99} sends $5 to me, I will send back ($0 - $5):

### Block: trust intro

**Q123** (DB/TB)

> In the following part please indicate to what extent you would think that ${Q99} trusts you.

### Randomizer: show 6 of 6 (evenly present: True)

#### Block: trust_0

**Q146** (DB/TB)

> If ${Q99} does not take their time to complete any of my blocks, I would think that...

Display logic: If game Is Equal to 1

**Q147** (DB/TB)

> If ${Q99} sends $0 to me, I would think that...

Display logic: If game Is Equal to 2

**trust_0** (Matrix/Likert)

Choices: 1=${Q99} trusts me...

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

#### Block: trust_1

**Q148** (DB/TB)

> If ${Q99} invests their time to complete 1 of my blocks, I would think that...

Display logic: If game Is Equal to 1

**Q149** (DB/TB)

> If ${Q99} sends $1 to me, I would think that...

Display logic: If game Is Equal to 2

**trust_1** (Matrix/Likert)

Choices: 1=${Q99} trusts me...

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

#### Block: trust_2

**Q150** (DB/TB)

> If ${Q99} invests their time to complete 2 of my blocks, I would think that...

Display logic: If game Is Equal to 1

**Q151** (DB/TB)

> If ${Q99} sends $2 to me, I would think that...

Display logic: If game Is Equal to 2

**trust_2** (Matrix/Likert)

Choices: 1=${Q99} trusts me...

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

#### Block: trust_3

**Q152** (DB/TB)

> If ${Q99} invests their time to complete 3 of my blocks, I would think that...

Display logic: If game Is Equal to 1

**Q153** (DB/TB)

> If ${Q99} sends $3 to me, I would think that...

Display logic: If game Is Equal to 2

**trust_3** (Matrix/Likert)

Choices: 1=${Q99} trusts me...

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

#### Block: trust_4

**Q154** (DB/TB)

> If ${Q99} invests their time to complete 4 of my blocks, I would think that...

Display logic: If game Is Equal to 1

**Q155** (DB/TB)

> If ${Q99} sends $4 to me, I would think that...

Display logic: If game Is Equal to 2

**trust_4** (Matrix/Likert)

Choices: 1=${Q99} trusts me...

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

#### Block: trust_5

**Q156** (DB/TB)

> If ${Q99} invests their time to complete 5 of my blocks, I would think that...

Display logic: If game Is Equal to 1

**Q157** (DB/TB)

> If ${Q99} sends $5 to me, I would think that...

Display logic: If game Is Equal to 2

**trust_5** (Matrix/Likert)

Choices: 1=${Q99} trusts me...

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

### Block: Manipulation Check All

**Closeness manipulati** (Matrix/Likert)

> In the scale below, please rate to what extent you feel close to ${Q99}.

Choices: 8=${Q99} is...

Scale: 1=1. Not close at all | 2=2 | 3=3 | 4=4 | 5=5 | 6=6 | 7=7 | 8=8 | 9=9 | 10=10. Very close

### Block: Demographics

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

**close_initial** (DB/TB)

> You are Participant B.
>
> You will play several rounds of the allocation game. Each round Participant A will be a different person. For example, if Participant A is a neighbor, then you would need to think of one of your neighbors and try to imagine how she/he is as a person, how she/he looks like, etc.
>
> We do not ask you to mention the names of people. However, before you play each round please try to imagine Participant A as vividly as possible. 
>
> In the next screen, we will ask you to imagine different people as Participant A and describe them briefly. 
>
> You will be always the Participant B and you can send some, all, or none of the amount you have to Participant A.

**Device** (MC/SAVR)

> To conclude, please answer these final questions:
>
> Which kind of device did you use while participating in this study?

Choices: 1=Smartphone | 2=Tablet | 3=Laptop | 4=Computer

**Navigate** (MC/SAVR)

> How did you navigate among choices?

Choices: 1=By touchpad | 2=By mouse | 3=Other

**Q40** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q231** (TE/SL)

> Please fill out, if you are Participant A:
>
> Among $6, I send Participant B:

**Q232** (TE/FORM)

> Please fill out, if you are Participant B:
>
> Please remember, that you can at most sent back the tripled amount of what Participant A had sent to you.

Choices: 2=If Participant A sends $1 to me, I will send back ($0 - $3): | 3=If Participant A sends $2 to me, I will send back ($0 - $6): | 4=If Participant A sends $3 to me, I will send back ($0 - $9): | 5=If Participant A sends $4 to me, I will send back ($0 - $12): | 6=If Participant A sends $5 to me, I will send back ($0 - $15): | 7=If Participant A sends $6 to me, I will send back ($0 - $18):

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

**Q39** (DB/GRB)

> cizgi.jpg

**Q40** (DB/GRB)

> cizgi.jpg

**Q41** (TE/SL)

> Participant A : Immediate kin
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

**Q43** (Matrix/Likert)

> What do you think each person will send to you in reality?

Choices: 8=immediate kin | 9=close friend | 10=acquaintance | 11=extended kin | 12=person from my state | 13=person from another state

Scale: 1=$1 | 2=$2 | 3=$3 | 4=$4 | 5=$5 | 6=$6

**Q44** (Matrix/Likert)

> How much would you send to each of the following people if you were Participant A?

Choices: 8=immediate kin | 9=close friend | 10=acquaintance | 11=extended kin | 12=person from my state | 13=person from another state

Scale: 1=$1 | 2=$2 | 3=$3 | 4=$4 | 5=$5 | 6=$6

**Q45** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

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

**close** (TE/SL)

> Participant A : Close friend
>
> Please take your time to imagine one of your close friends as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

Display logic: If close Is Equal to 1

**distant** (TE/SL)

> Participant A : Acquiantance
>
> Please take your time to imagine one of your acquiantance as Participant A. 
>
> What is the first thing that comes to your mind about her/him? Please describe her/him in a word or two in the text field below.

Display logic: If close Is Equal to 2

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

**acq_1** (Matrix/Likert)

> Participant A : Acquiantance
>
> Please remember, that you can at most sent back the tripled amount of what your acquaintance had sent to you.

Choices: 2=If an acquaintance sends $1 to me, I will send back ($0 - $3):

Scale: 1=Click to write Scale Point 1 | 2=Click to write Scale Point 2 | 3=Click to write Scale Point 3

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

**outgroup_1** (TE/FORM)

> Participant A : A person from another state
>
> Please remember, that you can at most sent back the tripled amount of what the person from another state had sent to you.

Choices: 2=If a person from another state sends $1 to me, I will send back ($0 - $3):

**outgroup_2** (TE/FORM)

> Participant A : A person from another state
>
> Please remember, that you can at most sent back the tripled amount of what the person from another state had sent to you.

Choices: 2=If a person from another state sends $2 to me, I will send back ($0 - $6):

**outgroup_3** (TE/FORM)

> Participant A : A person from another state
>
> Please remember, that you can at most sent back the tripled amount of what the person from another state had sent to you.

Choices: 2=If a person from another state sends $3 to me, I will send back ($0 - $9):

**outgroup_4** (TE/FORM)

> Participant A : A person from another state
>
> Please remember, that you can at most sent back the tripled amount of what the person from another state had sent to you.

Choices: 2=If a person from another state sends $4 to me, I will send back ($0 - $12):

**outgroup_5** (TE/FORM)

> Participant A : A person from another state
>
> Please remember, that you can at most sent back the tripled amount of what the person from another state had sent to you.

Choices: 2=If a person from another state sends $5 to me, I will send back ($0 - $15):

**outgroup_6** (TE/FORM)

> Participant A : A person from another state
>
> Please remember, that you can at most sent back the tripled amount of what the person from another state had sent to you.

Choices: 2=If a person from another state sends $6 to me, I will send back ($0 - $18):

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

**Q94** (Matrix/Likert)

> To what extent you think that close friend's decision signal trust?

Choices: 1=If X completes 0 blocks of you? | 2=Click to write Statement 2 | 3=Click to write Statement 3

Scale: 1=Click to write Scale Point 1 | 2=Click to write Scale Point 2 | 3=Click to write Scale Point 3

**Q95** (MC/SAVR)

> Click to write the question text

Choices: 1=Click to write Choice 1 | 2=Click to write Choice 2 | 3=Click to write Choice 3

**Q97** (DB/TB)

> We will ask you to make several decision about you and another person.
>
> Imagine that you have made a list of the 100 people closest to you in the world ranging from your dearest friend or relative at position #1 to a mere acquaintance at #100. The person at #1 would be someone you know well and is your closest friend or relative. The person at #100 might be someone you recognize and encounter but perhaps you only know their name.
>
> You do not have to physically create the list, just imagine that you have done so.

**Q101** (TE/SL)

> Please write down the person's name initials who may be the #100 in your list in the field below and continue. 
>  #100:

**Q124** (DB/TB)

> You are Participant B.
>
> You will play six rounds of the allocation game. Each round Participant A will be a different person. For example, if Participant A is a neighbor, then you would need to think of one of your neighbors and try to imagine how she/he is as a person, how she/he looks like, etc.
>
> We do not ask you to mention the names of people. However, before you play each round please try to imagine Participant A as vividly as possible. 
>
> You will be the Participant B and you can send some, all, or none of the amount you have to Participant A.
>
> Please continue to start the task.

**Q116** (DB/TB)

> Imagine that ${Q99} has a 3-year-old baby. She/he needs babysitting one evening. You love spending time with babies and she/he knows that you feel very well with children. You say ${Q99} that you can take care of her/his baby. 
>
> Please indicate to what extent you would think that ${Q99} trusts you in each of the following cases:

**Q118** (DB/TB)

> If ${Q45} accepts to lend $100, I would think that:

**Q124** (Matrix/Likert)

Choices: 1=If ${Q99} refuses to leave her/his baby to you. | 2=${Q99} is not sure about whether to leave her/his baby to you. | 3=Click to write Statement 3 | 4=Click to write Statement 4 | 5=Click to write Statement 5

Scale: 1=Click to write Scale Point 1 | 2=Click to write Scale Point 2 | 3=Click to write Scale Point 3

**Q125** (Matrix/Likert)

Choices: 1=If ${Q99} refuses to leave her/his baby to you. | 17=If ${Q99} is not sure about whether to leave her/his baby to you. | 18=If ${Q99} reluctantly agrees to leave her/his baby to you. | 19=If ${Q99} says he would not mind to leave her/his baby to you. | 20=If ${Q99} is happy about your offer and agrees to leave her/his baby to you. | 21=If ${Q99} says she/he would love to leave her/his baby to you.

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q126** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q127** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q128** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q129** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q130** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q131** (DB/TB)

**Q132** (DB/TB)

**Q133** (DB/TB)

**Q145** (TE/FORM)

> Participant A : Immediate kin
>
> Please remember, that you can at most sent back the tripled amount of what your immediate kin had sent to you.

Choices: 2=If my immediate kin sends $2 to me, I will send back ($0 - $6):

**game_description** (DB/TB)

> In this experiment you will be paired with a different person. Please keep in mind that this is an hypothetical decision task. We ask you to imagine that your decisions will affect your as well as the other participant's outcome. 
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


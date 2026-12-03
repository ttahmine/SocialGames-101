# ACP_DFG_5_11142019

Source: Qualtrics export (ACP_DFG_5_11142019.qsf), extracted 113 survey items. Survey status in export: Inactive. Created 2025-01-12 04:39:15.

### Block: Consent

**consent** (MC/SAVR)

> CONSENT TO PARTICIPATE IN RESEARCH
>
> You are invited to participate in a research project conducted by Ann-Christin Posten and Pinar Ugurlar, University of Cologne. This form describes the project and what you may expect if you decide to participate.
>
> In this study you will be asked to respond to mood questions and to imagine yourself in a couple of of situations. In the first situation, we will ask you to think yourself in an interaction with another person. We will ask you to specify how you would feel in this situation. Then, we will ask you to complete a resource allocation task between yourself and another person. 
>
> Please complete this study on your own time, when you are not rushed, in a quiet place. It will take about 5 minutes to complete. For your participation in this study, you will receive an Amazon payment of $0.70. The risks to participating are no greater than those encountered in everyday life. Your participation in this project is entirely voluntary. You may refuse to participate or withdraw at any time (for whatever reason).
>
> All personal data will be treated as strictly confidential. To allow scientific transparency, anonymized data of this research may be shared with third parties. The submission of responses will be taken as permission to use these in research analysis and in resulting publications. Submitted answers cannot be deleted.
>
> The investigators will answer any questions or concerns you have. If you have additional questions or concerns at any time, you may contact the researcher, by e-mail at pinar.ugurlar@uni-koeln.de.
>
> I have read, understood the above consent form and desire of my own free will to participate in this study.

Choices: 1=Yes, I would like to take part in this study and confirm that I AM A US RESIDENT, and I am 18 and older. | 2=No, I would not like to participate or am ineligible.

### Randomizer: show 1 of 3 (evenly present: True)

#### Embedded data: trust=1

#### Embedded data: trust=2

#### Embedded data: trust=3

### Randomizer: show 2 of 2 (evenly present: None)

#### Embedded data: close=1

#### Embedded data: close=2

### Block: PANAS

**PANAS** (Matrix/Likert)

> Please indicate the extent you have felt this way over the past week.

Choices: 1=Interested | 2=Distressed | 3=Excited | 4=Upset | 5=Strong | 6=Guilty | 7=Scared | 8=Hostile | 9=Enthusiastic | 10=Proud | 11=Irritable | 12=Alert | 13=Ashamed | 14=Inspired | 15=Nervous | 16=Determined | 17=Attentive | 18=Jittery | 19=Active | 20=Afraid

Scale: 1=1 Very slightly or not at all | 2=2 A little | 3=3 Moderately | 4=4 Quite a bit | 5=5 Extremely

### Block: Closeness

**Q48** (DB/TB)

> Imagine that you have made a list of the 100 people closest to you in the world ranging from your dearest friend or relative at position #1 to a mere acquaintance at #100. The person at #1 would be someone you know well and is your closest friend or relative. The person at #100 might be someone you recognize and encounter but perhaps you only know their name.
>
> You do not have to physically create the list, just imagine that you have done so.

**Close** (TE/SL)

> Please write down the person's name initials who may be the #1 in your list in the field below and continue. 
>
>  #1:

Display logic: If close Is Equal to 1

**Distant** (TE/SL)

> Please write down the person's name initials who may be the #100 in your list in the field below and continue. 
>
>  #100:

Display logic: If close Is Equal to 2

### Block: Sharing

**Q107** (DB/TB)

> You have responded to several mood items. Now please think that you may share your results with ${Close}. Please indicate below to what extent you will feel comfortable with sharing your results with ${Close}.

Display logic: If close Is Equal to 1

**Q86** (DB/TB)

> You have responded to several mood items. Now imagine that you can share your results with ${Distant}. Please indicate how comfortable you would feel about sharing your results with ${Distant}.

Display logic: If close Is Equal to 2

**I_would_share** (Matrix/Likert)

Choices: 1=I would feel comfortable sharing my results...

Scale: 1=1 Very slightly or not at all | 2=2 A little | 3=3 Moderately | 4=4 Quite a bit | 5=5 Extremely

### Block: Manipulation check_perceived trsut

**Q84** (DB/TB)

> Now, we ask you to imagine that ${Close} has responded to the same mood items and that we asked her/him to indicate whether she/he would share her/his result with you. Please specify how you would feel in response to ${Close}'s decision. 
>
> If ${Close} accepts to share her/his results with me, I would think that ${Close}:

Display logic: If close Is Equal to 1 And trust Is Equal to 1

**Q105** (DB/TB)

> Now, we ask you to imagine that ${Distant} has responded to the same mood items and that we asked her/him to indicate whether she/he would share her/his result with you. Please specify how you would feel in response to ${Distant}'s decision. 
>
> If ${Distant} accepts to share her/his results with me, I would think that ${Distant}:

Display logic: If close Is Equal to 2 And trust Is Equal to 1

**Q87** (DB/TB)

> Now, we ask you to imagine that ${Close} has responded to the same mood items and that we asked her/him to indicate whether she/he would share her/his result with you. Please specify how you would feel in response to ${Close}'s decision. 
>
> ​​​​​​​If ${Close} rejects to share her/his results with me with me, I would think that ${Close}:

Display logic: If close Is Equal to 1 And trust Is Equal to 2

**Q106** (DB/TB)

> Now, we ask you to imagine that ${Distant} has responded to the same mood items and that we asked her/him to indicate whether she/he would share her/his result with you. Please specify how you would feel in response to ${Distant}'s decision. 
>
> If ${Distant} rejects to share her/his results with me with me, I would think that ${Distant}:

Display logic: If close Is Equal to 2 And trust Is Equal to 2

**perceived trust** (Matrix/Likert)

Choices: 1=... trusts me.

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q110** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

### Block: Reward Instructions

**close SVO intro** (DB/TB)

> In the following task you have been paired with ${Close}, whom we will refer to as the other. All of your choices are completely confidential. You will be making a series of decisions about allocating resources between you and ${Close}. For each of the following questions, please indicate the distribution you prefer most by clicking the respective position along the midline. You can only make one mark for each question.
> Imagine that your decisions will yield money for both yourself and ${Close}. In the example below, a person has chosen to distribute money so that s/he receives 50 dollars, while the other person receives 40 dollars.
>
> There are no right or wrong answers, this is all about personal preferences. After you have made your decision, click on the distribution of money on the slide. As you can see, your choices will influence both the amount of money you receive as well as the amount of money the other (${Close}) receives.

Display logic: If close Is Equal to 1

**Q112** (DB/TB)

> In the following task you have been paired with ${Distant}, whom we will refer to as the other. All of your choices are completely confidential. You will be making a series of decisions about allocating resources between you and ${Distant}. For each of the following questions, please indicate the distribution you prefer most by clicking the respective position along the midline. You can only make one mark for each question.
> Imagine that your decisions will yield money for both yourself and ${Distant}. In the example below, a person has chosen to distribute money so that s/he receives 50 dollars, while the other person receives 40 dollars.
>
> There are no right or wrong answers, this is all about personal preferences. After you have made your decision, click on the distribution of money on the slide. As you can see, your choices will influence both the amount of money you receive as well as the amount of money the other (${Distant}) receives.

Display logic: If close Is Equal to 2

**distant SVO intro** (HotSpot/OnOff)

> Note that, once you click on one option, it will turn green. You have to click on the same option again to cancel your choice. Please be sure that there is only one marked option which shows your choice for each question.
>
> Please study the example below and continue to start the task.

Choices: 13=Region #1 | 14=Region #2 | 15=Region #3 | 16=Region #4 | 17=Region #5 | 18=Region #6 | 19=Region #7 | 20=Region #8 | 21=Region #9

Scale: 1=Off | 2=On

### Randomizer: show 6 of 6 (evenly present: None)

#### Block: SVO_one

**SVO_one** (HotSpot/OnOff)

Choices: 13=Region #1 | 14=Region #2 | 15=Region #3 | 16=Region #4 | 17=Region #5 | 18=Region #6 | 19=Region #7 | 20=Region #8 | 21=Region #9

Scale: 1=Off | 2=On

#### Block: SVO2

**SVO_two** (HotSpot/OnOff)

Choices: 13=Region #1 | 14=Region #2 | 15=Region #3 | 16=Region #4 | 17=Region #5 | 18=Region #6 | 19=Region #7 | 20=Region #8 | 21=Region #9

Scale: 1=Off | 2=On

#### Block: SVO3

**SVO_three** (HotSpot/OnOff)

Choices: 13=Region #1 | 14=Region #2 | 15=Region #3 | 16=Region #4 | 17=Region #5 | 18=Region #6 | 19=Region #7 | 20=Region #8 | 21=Region #9

Scale: 1=Off | 2=On

#### Block: SVO4

**SVO_four** (HotSpot/OnOff)

Choices: 13=Region #1 | 14=Region #2 | 15=Region #3 | 16=Region #4 | 17=Region #5 | 18=Region #6 | 19=Region #7 | 20=Region #8 | 21=Region #9

Scale: 1=Off | 2=On

#### Block: SVO5

**SVO_five** (HotSpot/OnOff)

Choices: 13=Region #1 | 14=Region #2 | 15=Region #3 | 16=Region #4 | 17=Region #5 | 18=Region #6 | 19=Region #7 | 20=Region #8 | 21=Region #9

Scale: 1=Off | 2=On

#### Block: SVO6

**SVO_six** (HotSpot/OnOff)

Choices: 13=Region #1 | 14=Region #2 | 15=Region #3 | 16=Region #4 | 17=Region #5 | 18=Region #6 | 19=Region #7 | 20=Region #8 | 21=Region #9

Scale: 1=Off | 2=On

### Block: Manipulation Check All

**Closeness manipulati** (Matrix/Likert)

> In the scale below, please rate to what extent you feel close the following people from your list:

Choices: 8=${Close}

Scale: 1=1. Not close at all | 2=2 | 3=3 | 4=4 | 5=5 | 6=6 | 7=7 | 8=8 | 9=9 | 10=10. Very close

Display logic: If close Is Equal to 1

**Q114** (Matrix/Likert)

> In the scale below, please rate to what extent you feel close the following people from your list:

Choices: 8=${Distant}

Scale: 1=1. Not close at all | 2=2 | 3=3 | 4=4 | 5=5 | 6=6 | 7=7 | 8=8 | 9=9 | 10=10. Very close

Display logic: If close Is Equal to 2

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

**close_initial** (DB/TB)

> In this experiment, we ask you to read the following case carefully and answer a few questions about this case. 
>
> Imagine that someone you know has a 3-year-old baby. This person needs babysitting one evening. You love spending time with babies and this person knows that you feel very well with children. You say this person that you can take care of her/his baby. 
>
> Please take your time and ensure that you understand the case above. On the next pages you will be asked to evaluate this situation.

Display logic: If context Is Equal to 2

**Q40** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q43** (Matrix/Likert)

Choices: 8=${Close} | 9=${Distant}

Scale: 2=Accepts | 11=Rejects

**close_accept** (Matrix/Likert)

Choices: 1=Distressed | 2=Fearful | 3=Nervous | 4=Jittery | 5=Anxious | 6=Annoyed | 7=Enthusiastic | 8=Excited | 9=Elated | 10=Peppy | 11=Euphoric | 12=Lively | 13=Angry | 14=Guilty | 15=Surprised | 16=Happy | 17=Sad

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**close_money_accept** (DB/TB)

> Please in the scale below indicate how you would feel:
>
> ${Close} accepts to lend $100.

Display logic: If context Is Equal to 1

**close_baby_accept** (DB/TB)

> Please in the scale below indicate how you would feel if:
>
>  ${Close} accepts to leave her/his baby to you.

Display logic: If context Is Equal to 2

**Q422** (DB/TB)

> Please in the scale below indicate how you would feel if: 
>
> ${Distant} accepts to lend $100.

Display logic: If context Is Equal to 1

**Q426** (DB/TB)

> Please in the scale below indicate how you would feel if:
>
> ${Distant} accepts to leave her/his baby to you.

Display logic: If context Is Equal to 2

**distant_accept** (Matrix/Likert)

Choices: 1=Distressed | 2=Fearful | 3=Nervous | 4=Jittery | 5=Anxious | 6=Annoyed | 7=Enthusiastic | 8=Excited | 9=Elated | 10=Peppy | 11=Euphoric | 12=Lively | 13=Angry | 14=Guilty | 15=Surprised | 16=Happy | 17=Sad

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q431** (DB/TB)

> Please in the scale below indicate how you would feel if:
>
> ${Close} refuses to lend $100.

Display logic: If context Is Equal to 1

**Q435** (DB/TB)

> Please in the scale below indicate how you would feel if:
>
>  ${Close} refuses to leave her/his baby to you.

Display logic: If context Is Equal to 2

**close_reject** (Matrix/Likert)

Choices: 1=Distressed | 2=Fearful | 3=Nervous | 4=Jittery | 5=Anxious | 6=Annoyed | 7=Enthusiastic | 8=Excited | 9=Elated | 10=Peppy | 11=Euphoric | 12=Lively | 13=Angry | 14=Guilty | 15=Surprised | 16=Happy | 17=Sad

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q442** (DB/TB)

> Please in the scale below indicate how you would feel if:
>
> ${Distant} refuses to lend $100.

Display logic: If context Is Equal to 1

**Q446** (DB/TB)

> Please in the scale below indicate how you would feel if:
>
> ${Distant} refuses to leave her/his baby to you.

Display logic: If context Is Equal to 2

**distant reject** (Matrix/Likert)

Choices: 1=Distressed | 2=Fearful | 3=Nervous | 4=Jittery | 5=Anxious | 6=Annoyed | 7=Enthusiastic | 8=Excited | 9=Elated | 10=Peppy | 11=Euphoric | 12=Lively | 13=Angry | 14=Guilty | 15=Surprised | 16=Happy | 17=Sad

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q100** (DB/TB)

> If ${Close} accepts to leave her/his baby to me, I would think that:

Display logic: If context Is Equal to 2

**Q101** (DB/TB)

> If ${Close} accepts to lend $100, I would think that:

Display logic: If context Is Equal to 1

**Q454** (DB/TB)

> If ${Close} rejects to lend $100, I would think that:

Display logic: If context Is Equal to 1

**Q455** (DB/TB)

> If ${Close} rejects to leave her/his baby to me, I would think that:

Display logic: If context Is Equal to 2

**Q456** (Matrix/Likert)

Choices: 1=${Close} trusts me. | 2=${Close} distrusts me. | 3=${Close} likes me. | 4=${Close} dislikes me.

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q457** (DB/TB)

> If ${Distant} accepts to lend $100, I would think that:

Display logic: If context Is Equal to 1

**Q458** (DB/TB)

> If ${Distant} accepts to leave her/his baby to me, I would think that:

Display logic: If context Is Equal to 2

**Q459** (Matrix/Likert)

Choices: 1=${Distant} trusts me. | 2=${Distant} distrusts me. | 3=${Distant} likes me. | 4=${Distant} dislikes me.

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q460** (DB/TB)

> If ${Distant} rejects to lend $100, I would think that:

Display logic: If context Is Equal to 1

**Q461** (DB/TB)

> If ${Distant} rejects to leave her/his baby to me, I would think that:

Display logic: If context Is Equal to 2

**Q462** (Matrix/Likert)

Choices: 1=${Distant} trusts me. | 2=${Distant} distrusts me. | 3=${Distant} likes me. | 4=${Distant} dislikes me.

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q47** (DB/TB)

> What do you think each person will do in reality? Will she/he accept or reject to lend $100?

Display logic: If context Is Equal to 1

**Q48** (DB/TB)

> What do you think each person will do in reality? Will she/he accept or reject to leave her/his baby?

Display logic: If context Is Equal to 2

**close2_accept_reward** (MC/SAHR)

> If ${Close} accepts to leave her/his baby to me, I would trust her / him:

Choices: 1=Less | 2=The Same | 3=More

Display logic: If context Is Equal to 2

**close_accept_reward** (MC/SAHR)

> If ${Close} accepts to lend $100, I would trust her / him:

Choices: 4=Less | 5=The Same | 6=More

Display logic: If context Is Equal to 1

**close_reject_reward** (MC/SAHR)

> If ${Close} rejects to lend $100, I would trust her / him:

Choices: 4=Less | 5=The Same | 6=More

Display logic: If context Is Equal to 1

**distant_accept_rewar** (MC/SAHR)

> If ${Distant} accepts to lend $100, I would trust her / him:

Choices: 4=Less | 5=The Same | 7=More

Display logic: If context Is Equal to 1

**distant_reject_rewar** (MC/SAHR)

> If ${Distant} rejects to lend $100, I would trust her / him:

Choices: 4=Less | 5=The Same | 7=More

Display logic: If context Is Equal to 1

**close2_reject_reward** (MC/SAHR)

> If ${Close} rejects to leave her/his baby to me, I would trust her / him:

Choices: 1=Less | 2=The Same | 4=More

Display logic: If context Is Equal to 2

**distant2_accept_rewa** (MC/SAHR)

> If ${Distant} accepts to leave her/his baby to me, I would trust her / him:

Choices: 1=Less | 2=The Same | 4=More

Display logic: If context Is Equal to 2

**distant2_reject_rewa** (MC/SAHR)

> If ${Distant} rejects to leave her/his baby to me, I would trust her / him:

Choices: 1=Less | 2=The Same | 4=More

Display logic: If context Is Equal to 2

**Q53** (DB/TB)

> In the following part we ask you to state whether the level of trust you feel towards ${Close} would change in response to their behavior.

**Deserved** (Matrix/Likert)

Choices: 1=${Close} | 2=${Distant}

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q55** (DB/TB)

> Please once again imagine that the other person rejected you.
>
> Do you think that you would have deserved to receive 100$, if the other person is:

Display logic: If context Is Equal to 1

**Q56** (DB/TB)

> Please once again imagine that the other person rejected you.
>
> Do you think that you would have deserved to be entrusted with the child-care, if the other person is:

Display logic: If context Is Equal to 2

**Q57** (MC/SAHR)

> If she/he would ask me a favor, I would:

Choices: 1=Decline | 2=Help

Display logic: If context Is Equal to 1

**Q58** (MC/SAHR)

> If she/he would ask me a favor, I would:

Choices: 1=Decline | 2=Help

Display logic: If context Is Equal to 1

**Q59** (MC/SAHR)

> If she/he would ask me a favor, I would:

Choices: 1=Decline | 2=Help

Display logic: If context Is Equal to 1

**Q60** (MC/SAHR)

> If she/he would ask me a favor, I would:

Choices: 1=Decline | 2=Help

Display logic: If context Is Equal to 1

**Q61** (MC/SAHR)

> If she/he would ask me a favor, I would:

Choices: 1=Decline | 2=Help

Display logic: If context Is Equal to 2

**Q62** (MC/SAHR)

> If she/he would ask me a favor, I would:

Choices: 1=Decline | 2=Help

Display logic: If context Is Equal to 2

**Q63** (MC/SAHR)

> If she/he would ask me a favor, I would:

Choices: 1=Decline | 2=Help

Display logic: If context Is Equal to 2

**distant_favor_reject** (MC/SAHR)

> If ${Distant} rejects to leave her/his baby to me and then asks me for a favor, I would be willing to help her/him:

Choices: 1=Less | 2=The Same | 16=More

Display logic: If context Is Equal to 2

**Q65** (DB/TB)

> In the following part, we will ask you to specify how you would feel in the situation described, depending on the response of the other person.

**Q66** (MC/SAHR)

> If she/he would ask me a favor, I would:

Choices: 1=Decline | 2=Help

Display logic: If context Is Equal to 2

**Q67** (MC/SAVR)

> Click to write the question text

Choices: 1=Click to write Choice 1 | 2=Click to write Choice 2 | 3=Click to write Choice 3

**distant_favor_reject** (MC/SAHR)

> If ${Distant} rejects to lend $100 and then asks me for a favor, I would be willing to help her/him:

Choices: 1=Less | 2=The Same | 16=More

Display logic: If context Is Equal to 1

**Q69** (MC/SAVR)

> Click to write the question text

Choices: 1=Click to write Choice 1 | 2=Click to write Choice 2 | 3=Click to write Choice 3

**close1_favor_accept** (MC/SAHR)

> If ${Close} accepts to lend $100 and then asks me for a favor, I would be willing to help her/him:

Choices: 1=Less | 2=The Same | 16=More

Display logic: If context Is Equal to 1

**Q71** (MC/SAVR)

> Click to write the question text

Choices: 1=Click to write Choice 1 | 2=Click to write Choice 2 | 3=Click to write Choice 3

**close2_favor_accept** (MC/SAHR)

> If ${Close} accepts to leave her/his baby to me and then asks me for a favor, I would be willing to help her/him:

Choices: 1=Less | 2=The Same | 16=More

Display logic: If context Is Equal to 2

**distant2_favor_accep** (MC/SAHR)

> If ${Distant} accepts to leave her/his baby to me and then asks me for a favor, I would be willing to help her/him:

Choices: 1=Less | 2=The Same | 16=More

Display logic: If context Is Equal to 2

**distant1_favor_accep** (MC/SAHR)

> If ${Distant} accepts to lend $100 and then asks me for a favor, I would be willing to help her/him:

Choices: 1=Less | 2=The Same | 16=More

Display logic: If context Is Equal to 1

**close1_favor_reject** (MC/SAHR)

> If ${Close} rejects to lend $100 and then asks me for a favor, I would be willing to help her/him:

Choices: 1=Less | 2=The Same | 16=More

Display logic: If context Is Equal to 1

**close2_favor_reject** (MC/SAHR)

> If ${Close} rejects to leave her/his baby to me and then asks me for a favor, I would be willing to help her/him:

Choices: 1=Less | 2=The Same | 16=More

Display logic: If context Is Equal to 2

**Q79** (Matrix/Likert)

> Indicate the extent you have felt this way over the past week.

Choices: 1=Interested | 2=Distressed | 3=Excited | 4=Upset | 5=Strong | 6=Guilty | 7=Scared | 8=Hostile | 9=Enthusiastic | 10=Proud | 11=Irritable | 12=Alert | 13=Ashamed | 14=Inspired | 15=Nervous | 16=Determined | 17=Attentive | 18=Jittery | 19=Active | 20=Afraid

Scale: 1=1 Very slightly or not at all | 2=2 A little | 3=3 Moderately | 4=4 Quite a bit | 5=5 Extremely

**Q80** (MC/SAVR)

> Would you share your results with close?

Choices: 1=Yes | 2=Not sure | 3=No

**Q81** (MC/SAVR)

> Click to write the question text

Choices: 1=Click to write Choice 1 | 2=Click to write Choice 2 | 3=Click to write Choice 3

**Q82** (MC/SAVR)

> Imagine that Close completed this scale too. How would you feel if Close agreed sharing her results with you?

Choices: 1=Happy | 2=Angry | 3=Surprised

**Q83** (MC/SAVR)

> Click to write the question text

Choices: 1=Click to write Choice 1 | 2=Click to write Choice 2 | 3=Click to write Choice 3

**Q85** (MC/SAVR)

> Would you share your results with DISTANT?

Choices: 1=Yes | 2=Not sure | 3=No

**Q87** (MC/SAVR)

> Imagine that Close completed this scale too. How would you feel if Close did not want share this scale with you?

Choices: 1=Happy | 2=Angry | 3=Surprised

**Q93** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q97** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q101** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q105** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q109** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q113** (Timing/PageTimer)

> Timing

Choices: 1=First Click | 2=Last Click | 3=Page Submit | 4=Click Count

**Q102** (DB/GRB)

> Sudoku

**Q104** (Matrix/Likert)

Choices: 1=${Q48} trusts me.

Scale: 1=0 Not at all | 2=1 Very slightly | 3=2 Somewhat | 4=3 Modereate amount | 5=4 Much | 6=5 Very much | 7=6 Extremely much

**Q109** (DB/TB)

> Now, we ask you to imagine that ${Close} has responded to the same mood items and that we asked her/him to indicate whether she/he would share her/his result with you. 
>
> Please specify how you would feel in response to ${Close}'s decision.

Display logic: If close Is Equal to 1

**Q111** (DB/TB)

> Now, we ask you to imagine that ${Distant} has responded to the same mood items and that we asked her/him to indicate whether she/he would share her/his result with you. 
>
> Please specify how you would feel in response to ${Distant}'s decision.

Display logic: If close Is Equal to 2

**game_description** (DB/TB)

> In this experiment, we ask you to read the following case
> carefully and answer a few questions about this case. 
>
> Imagine that you only do MTurk tasks with your computer and
> that MTurk payments are your only income. Unfortunately, your computer was
> broken and you need to buy a new one. If you buy the new computer in cash, you
> will receive a special discount. You need another $100 to buy the new computer. You've
> decided to borrow this amount from someone you know who has sufficient money freely available. You say this person that you
> can pay the $100 you borrowed back in a month by completing sufficient more MTurk Hits on this new computer. 
>
> Please take your time and ensure that you understand the case above. On the next pages you will be asked to evaluate this situation.

Display logic: If context Is Equal to 1


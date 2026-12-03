********************************************************************************
********************************************************************************
********************************************************************************
********************************************************************************
************ The Development of Ingroup Favoritism in Repeated *****************
************************** Social Dilemmas *************************************
********************************************************************************
****************** Angela R. Dorrough, Andreas Glöckner, ***********************
******************* Marie Hellmann, & Irena Ebert ******************************
********************************************************************************
**********            Last changed - 03/04/2017                *****************
********************************************************************************
********************************************************************************

clear
cd "C:\Users\Angie\Desktop\Development of Ingroup Favoritism in Repeated social dilemmas"
insheet using "data_all.csv", delimiter(";")

********** drop incomplete cases and rename participants who entered a wrong number

drop if vpn ==.
replace vpn=207 if vpn==27
replace vpn=313 if vpn==1
replace vpn=319 if vpn==7

forvalues x = 0/19 {
rename results`x'1 action`x'
}

forvalues x = 0/19 {
rename results`x'2 belief`x'
}

forvalues x = 0/19 {
rename results`x'3 win`x'
}

forvalues x = 0/19 {
rename results`x'4 totalwin`x'
}

****** generate conditions (ingroup vs. outgroup first)

gen condition=1
replace condition=2 if vpn>200 & vpn<300
replace condition=2 if vpn>700 & vpn<800
replace condition=2 if vpn>900

reshape long belief action win totalwin, i(vpn) j(round)

gen runde = round+1
drop round
rename runde round

gen ingroup = 0
replace ingroup = 1 if condition == 1  & round <11
replace ingroup = 1 if condition == 2 & round >10

gen pointsrec=(win-10+action)/2

gen erfurt = 0
replace erfurt = 1 if mod(vpn,100) >= 13

gen study1=0
replace study1=1 if vpn < 400

gen part = 1 if round < 11
replace part = 2 if round > 10

rename vpnnumber vpn

***************** generate session number 

gen session = int(vpn/100) + 1
sort vpn round
by vpn: gen lag_win = win[_n-1]

drop extrabelief0- extrabelief1

save Data_all.dta, replace

************ insheet closeness measure*******+

insheet using closeness_all.csv, delimiter(",") clear

rename runde1_unibonnbzwerfurtandereuni we_them1
rename runde1_ichselbstunibonnbzwerfurt i_we1
rename runde1_ichselbstandereuniversitt i_them1

rename runde2_unibonnbzwerfurtandereuni we_them2
rename runde2_ichselbstunibonnbzwerfurt i_we2
rename runde2_ichselbstandereuniversitt i_them2

rename runde3_unibonnbzwerfurtandereuni we_them3
rename runde3_ichselbstunibonnbzwerfurt i_we3
rename runde3_ichselbstandereuniversitt i_them3

save closeness.dta , replace

merge m:m vpn using data_all.dta

save data_all.dta, replace

********************************************************************* Analyses from here **************************************************************************
*******************************************************************************************************************************************************************
clear
cd "C:\Users\Angie\Desktop\Development of Ingroup Favoritism in Repeated social dilemmas"
use data_all.dta

****************************************************************************Experiment 1******************************************

*****Closeness

ttest i_we1 == i_them1 if i_we1!=. & round ==1&study1==1

****Overall Ingroup Favoritism Expectations and Cooperation
****Condition 0 = ingroup first, Condition 1 = Outgroup first
****Lab 0 = Bonn; Lab 1 = Erfurt

replace condition = 0 if condition == 1
replace condition = 1 if condition == 2
gen lab = 0
replace lab = 1 if erfurt == 1

preserve 
keep if study1==1


********** ingroup favoritism in actions and expectations (Table 1)

eststo clear
xi3: reg action ingroup lab condition, cluster (vpn)
eststo
esizei 72 4.423611 3.544629 72 3.722222 3.225085

xi3: reg belief ingroup lab condition, cluster (vpn)
eststo
esizei 72 4.818056  3.134705  72 4.077778   3.013102
esttab using ingroupfavoritism1.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

***check for fixed effects model (footnote 5)

xtset vpn
xi3: xtreg action ingroup, fe
xtset vpn
xi3: xtreg belief ingroup, fe

***ingroup favoritism static or dynamic? 
***Calculating a bias score per round: mean ingroup cooperation minus mean outgroup cooperation (collapsed over all participants)

mean action if ingroup == 0,over(round)
matrix m1= e(b)
mean action if ingroup == 1,over(round)
matrix m2= e(b)
matrix m1t = m1'
matrix m2t = m2'
clear 
svmat m1t
svmat m2t
gen bias = m2t-m1t
gen round = _n
reg bias round

************ same analysis without first round (footnote 3)
reg bias round if round !=1

***control for group change
gen first = 1 if round < 11
replace first = 0 if round > 10
reg bias round first

twoway scatter bias round || lfit bias round || lfit bias round if round <11 || ///
 lfit bias round if round >10 , xtitle(round) ytitle(bias scores (ingroup-outgroup)) ///
 legend(lab(1 "scores") lab(2 "overall fit") lab(3 "fit before" "restart") lab(4 "fit after" "restart") rows(2))  ///
 xsize(4) title(Experiment 1) graphregion(fcolor(gs14) lcolor(gs14) ifcolor(gs14) ilcolor(gs14)) 
 graph save bias1, replace
 
restore 

***** first round vs. last round (Table 2)

eststo clear
reg action ingroup lab if round==1 & study1==1
eststo
reg action ingroup lab if round==20 & study1==1
eststo 
esttab using firstlast1.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

*** control for prior round win

reg action ingroup lab lag_win if round==20 & study1==1

*** Generalization (Table 3)

sort study1 vpn part round
by study1 vpn part : gen bel_update = belief - belief[_n-1]
by study1 vpn part : gen prev_pos_bel = pointsrec[_n-1] -belief[_n-1] 
by study1 vpn part : gen lag_rec = pointsrec[_n-1]

center prev_pos_bel 
rename c_prev_pos_bel c_prev_bel

gen pos_ind = 0 if prev_pos_bel == 0
replace pos_ind = -1 if prev_pos_bel < 0 
replace pos_ind = 1 if prev_pos_bel > 0 

center ingroup  
center round 

eststo clear
xi3: reg bel_update c_prev_bel*c_ingroup lab condition if pos_ind == 1 & study1 == 1,  cluster(vpn)
eststo
xi3: reg bel_update c_prev_bel*c_ingroup  lab condition  if pos_ind == -1 & study1 == 1 , cluster(vpn)
eststo 
esttab using generalization1.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

*** control for last win

xi3: reg bel_update c_prev_bel*c_ingroup lab condition lag_win if pos_ind == 1 & study1 == 1,  cluster(vpn)
xi3: reg bel_update c_prev_bel*c_ingroup  lab condition lag_win if pos_ind == -1 & study1 == 1 , cluster(vpn)

***check with fixed effects model

xtset vpn
xi3: xtreg bel_update c_prev_bel*c_ingroup if pos_ind == 1 & study1 == 1, fe
xi3: xtreg bel_update c_prev_bel*c_ingroup if pos_ind == -1 & study1 == 1 , fe

***Group Change (Table 4)

gen last3 = 0 if round == 10
replace last3 = 1 if round == 11
center last3

preserve
keep if study1 ==1
keep if last3 != .

keep action belief c_ingroup vpn c_last3 last3 ingroup lab round ingroup lag_win

eststo clear
xi3: reg action lab c_ingroup*c_last3, cluster(vpn)
eststo
xi3: reg action lab belief c_ingroup*c_last3, cluster(vpn)
eststo
esttab using groupchange1.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r


***Sobel Mediation

generate interaction = c_ingroup*c_last3
sgmediation action, mv(belief) iv(interaction) cv(lab c_ingroup c_last3) 

xi3: reg action belief c_ingroup c_last3 interaction lab, cluster(vpn)
bootstrap r(dir_eff) r(ind_eff), cluster(vpn) reps(500): sgmediation action, mv(belief) iv(interaction) cv(lab c_ingroup c_last3) 
estat bootstrap, percentile bc 

*** check for prior round win

xi3: reg action lab c_ingroup*c_last3 lag_win, cluster(vpn)
xi3: reg action lab belief c_ingroup*c_last3 lag_win, cluster(vpn)


reg action ingroup lab if round==10
reg action ingroup lab if round==11 

*** check for prior round win

reg action ingroup lab lag_win if round==10
reg action ingroup lab lag_win if round==11 

xi3: reg action lab belief lag_win c_ingroup*c_last3, cluster(vpn)

restore

*** development between rounds 11 and 20

gen last2 = 0 if round == 11
replace last2 = 1 if round == 20
center last2

preserve
keep if study1 ==1
keep if last2 != .
keep action belief c_ingroup vpn c_last2 lab round ingroup
xi3: reg action lab c_ingroup*c_last2, cluster(vpn)
xi3: reg action lab belief c_ingroup*c_last2, cluster(vpn)
restore


*** development between rounds 1 and 10

gen last4= 0 if round == 1
replace last4= 1 if round == 10
center last4

preserve
keep if study1 ==1
keep if last4 != .
keep action belief c_ingroup vpn c_last4 lab round ingroup
xi3: reg action lab c_ingroup*c_last4, cluster(vpn)
xi3: reg action lab belief c_ingroup*c_last4, cluster(vpn)
restore


****************************************************************************Experiment 2******************************************

*****Closeness

ttest i_we1 == i_them1 if i_we1!=. & round ==1&study1==0

****Overall Ingroup Favoritism Expectations and Cooperation
****Condition 0 = ingroup first, Condition 1 = Outgroup first
****Lab 0 = Bonn; Lab 1 = Erfurt


**** ingroup favoritism in actions and expectations (Table 1)

preserve
keep if study1 == 0
eststo clear
xi3: reg action ingroup lab condition, cluster (vpn)
eststo
esizei 96 4.6375 3.793943  96 3.632292  3.342337

xi3: reg belief ingroup lab condition, cluster (vpn)
eststo
esizei 96 4.917708 3.444253 96 3.771875 2.921825
esttab using ingroupfavoritism2.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

***control for previous win
xi3: reg action ingroup lab condition lag_win, cluster (vpn)
xi3: reg belief ingroup lab condition lag_win, cluster (vpn)

***check for fixed effects model

xtset vpn
xi3: xtreg action ingroup, fe
xtset vpn
xi3: xtreg belief ingroup, fe

***ingroup favoritism static or dynamic? 
***Calculating a bias score per round: mean ingroup cooperation minus mean outgroup cooperation (collapsed over all participants)

mean action if ingroup == 0,over(round)
matrix m1= e(b)
mean action if ingroup == 1,over(round)
matrix m2= e(b)
matrix m1t = m1'
matrix m2t = m2'
clear 
svmat m1t
svmat m2t
gen bias = m2t-m1t
gen round = _n
reg bias round


***control for group change
gen first = 1 if round < 11
replace first = 0 if round > 10
reg bias round first

twoway scatter bias round || lfit bias round || lfit bias round if round <11 || ///
 lfit bias round if round >10 , xtitle(round) ytitle(bias scores (ingroup-outgroup)) ///
 legend(lab(1 "scores") lab(2 "overall fit") lab(3 "fit before" "restart") lab(4 "fit after" "restart") rows(2))  ///
 xsize(4) title(Experiment 2) graphregion(fcolor(gs14) lcolor(gs14) ifcolor(gs14) ilcolor(gs14)) 

 graph save bias2, replace

restore 

*** first round vs. last round (Table 2)

eststo clear
reg action ingroup lab if round==1 & study1==0
eststo
reg action ingroup lab if round==20 & study1==0
eststo
esttab using firstlast2.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

*** Generalization (Table 3)

eststo clear
xi3: reg bel_update c_prev_bel*c_ingroup lab condition if pos_ind == 1 & study1 == 0,  cluster(vpn)
eststo
xi3: reg bel_update c_prev_bel*c_ingroup  lab condition  if pos_ind == -1 & study1 == 0 , cluster(vpn)
eststo
esttab using generalization2.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

*** control for last win

xi3: reg bel_update c_prev_bel*c_ingroup lab condition lag_win if pos_ind == 1 & study1 == 0,  cluster(vpn)
xi3: reg bel_update c_prev_bel*c_ingroup  lab condition lag_win if pos_ind == -1 & study1 == 0 , cluster(vpn)

***check with fixed effects model

xtset vpn
xi3: xtreg bel_update c_prev_bel*c_ingroup if pos_ind == 1 & study1 == 1, fe
xi3: xtreg bel_update c_prev_bel*c_ingroup if pos_ind == -1 & study1 == 1 , fe

***Group Change (Table 4)

preserve
keep if study1 ==0
keep if last3 != .
keep action belief c_ingroup vpn c_last3 lab round ingroup lag_win

eststo clear
xi3: reg action lab c_ingroup*c_last3, cluster(vpn)
eststo
xi3: reg action lab belief c_ingroup*c_last3, cluster(vpn)
eststo
esttab using groupchange2.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r


***control for prior round win

xi3: reg action lab lag_win c_ingroup*c_last3, cluster(vpn)
xi3: reg action lab belief lag_win c_ingroup*c_last3, cluster(vpn)

restore

*** development between rounds 10 and 20
preserve
keep if study1 ==0
keep if last2 != .
keep action belief c_ingroup vpn c_last2 lab round ingroup
xi3: reg action lab c_ingroup*c_last2, cluster(vpn)
restore

*** development between rounds 1 and 10
preserve
keep if study1 ==0
keep if last4 != .
keep action belief c_ingroup vpn c_last4 lab round ingroup
xi3: reg action lab c_ingroup*c_last4, cluster(vpn)
restore

********************************************************************Overall Analyses***************************

*** ingroup favoritism (Table 1)

eststo clear
xi3: reg action ingroup lab condition, cluster (vpn)
eststo

xi3: reg belief ingroup lab condition, cluster (vpn)
eststo

esttab using ingroupfavoritism3.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

***first vs. last round (Table 2)

eststo clear
reg action ingroup lab if round==1 
eststo
reg action ingroup lab if round==20 
eststo
esttab using firstlast3.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

***Development of Ingroup Favoritism (round 1 - 20)

***ingroup favoritism static or dynamic? 
***Calculating a bias score per round: mean ingroup cooperation minus mean outgroup cooperation (collapsed over all participants)

preserve
mean action if ingroup == 0,over(round)
matrix m1= e(b)
mean action if ingroup == 1,over(round)
matrix m2= e(b)
matrix m1t = m1'
matrix m2t = m2'
clear 
svmat m1t
svmat m2t
gen bias = m2t-m1t
gen round = _n
reg bias round

***control for group change
gen first = 1 if round < 11
replace first = 0 if round > 10
reg bias round first 

restore 

*** Generalization (Table 3)

eststo clear
xi3: reg bel_update c_prev_bel*c_ingroup lab condition if pos_ind == 1,  cluster(vpn)
eststo 
xi3: reg bel_update c_prev_bel*c_ingroup  lab condition  if pos_ind == -1, cluster(vpn)
eststo
esttab using generalization3.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

***control for prior round win

xi3: reg bel_update c_prev_bel*c_ingroup lag_win lab condition if pos_ind == 1,  cluster(vpn)
xi3: reg bel_update c_prev_bel*c_ingroup  lag_win lab condition  if pos_ind == -1, cluster(vpn)

***check with fixed effects model

xtset vpn
xi3: xtreg bel_update c_prev_bel*c_ingroup if pos_ind == 1, fe
xi3: xtreg bel_update c_prev_bel*c_ingroup if pos_ind == -1, fe

*** Group Change

preserve
keep if last3 != .
keep action belief c_ingroup vpn c_last3 lab round ingroup lag_win

eststo clear
xi3: reg action lab c_ingroup*c_last3 , cluster(vpn)
eststo
xi3: reg action lab belief c_ingroup*c_last3, cluster(vpn)
eststo
esttab using groupchange3.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

***mediation Sobel

generate interaction = c_ingroup*c_last3
sgmediation action, mv(belief) iv(interaction) cv(lab c_ingroup c_last3) 

xi3: reg action belief c_ingroup c_last3 interaction lab, cluster(vpn)
bootstrap r(dir_eff) r(ind_eff), cluster(vpn) reps(500): sgmediation action, mv(belief) iv(interaction) cv(lab c_ingroup c_last3) 
estat bootstrap, percentile bc 


***control for prior win

xi3: reg action lab c_ingroup*c_last3 lag_win, cluster(vpn)
xi3: reg action lab belief c_ingroup*c_last3 lag_win, cluster(vpn)

restore

*** development between rounds 11 and 20

preserve
keep if last2 != .
keep action belief c_ingroup vpn c_last2 lab round ingroup lag_win
xi3: reg action lab c_ingroup*c_last2, cluster(vpn)

*control for prior win
xi3: reg action lab lag_win c_ingroup*c_last2, cluster(vpn)
restore

*** development between rounds 1 and 10

preserve
keep if last4 != .
keep action belief c_ingroup vpn c_last4 lab round ingroup lag_win
xi3: reg action lab c_ingroup*c_last4, cluster(vpn)

***control for prior win 

xi3: reg action lab lag_win c_ingroup*c_last4, cluster(vpn)

restore

*** expectations

xi3: reg belief ingroup lab if round==1, cluster (vpn)

*** development between rounds 1 and 10

preserve
keep if last4 != .
keep action belief c_ingroup vpn c_last4 lab round ingroup
xi3: reg belief lab c_ingroup*c_last4, cluster(vpn)
restore

preserve
gen last= 0 if round == 1
replace last= 1 if round == 20
keep if last != .
center last
reg belief ingroup lab if round==1

xi3: reg belief lab c_ingroup*c_last, cluster(vpn)

restore

**** additionally controlling for study

*** Generalization

xi3: reg bel_update c_prev_bel*c_ingroup lab condition study1 if pos_ind == 1,  cluster(vpn)
xi3: reg bel_update c_prev_bel*c_ingroup  lab condition study1 if pos_ind == -1, cluster(vpn)

***Group Change

preserve
keep if last3 != .
keep action belief c_ingroup vpn c_last3 lab round ingroup study1
xi3: reg action lab c_ingroup*c_last3 study1, cluster(vpn)
xi3: reg action lab belief c_ingroup*c_last3 study1, cluster(vpn)
restore

*** development between rounds 10 and 20
preserve
keep if last2 != .
keep action belief c_ingroup vpn c_last2 lab round ingroup study1
xi3: reg action lab c_ingroup*c_last2, cluster(vpn)
restore

*** development between rounds 1 and 10
preserve
keep if last4 != .
keep action belief c_ingroup vpn c_last4 lab round ingroup study1
xi3: reg action lab c_ingroup*c_last4, cluster(vpn)
restore

*** expectations

xi3: reg belief ingroup lab study1 if round==1, cluster (vpn)

preserve
keep if last4 != .
keep action belief c_ingroup vpn c_last4 lab round ingroup study1
xi3: reg belief lab c_ingroup*c_last4 study1, cluster(vpn)
restore

preserve
keep if last2 != .
keep belief c_ingroup vpn c_last2 lab round ingroup study1
xi3: reg belief lab c_ingroup*c_last2, cluster(vpn)
xi3: reg belief lab c_ingroup*c_last2 study1, cluster(vpn)
restore

**** check for jump
gen round10 = action if round==10
bysort vpn: egen jump = max (round10)

preserve
keep if last3 != .
keep belief c_ingroup vpn c_last3 lab round ingroup study1 action jump
xi3: reg action lab c_ingroup*c_last3 jump, cluster(vpn)
restore

**********************************************************************************graphs*************************

***Figure 1

graph drop _all

 graph combine bias1.gph bias2.gph ,ycommon 
 
 save bias, replace


****Figure 2

label define ingroup 0 "outgroup" 1 "ingroup"
label values ingroup ingroup

graph drop _all
scatter bel_update prev_pos_bel if pos_ind == 1 & study1== 1, jitter(2) msize(vsmall)|| /// 
  lfit bel_update prev_pos_bel  if pos_ind == 1 & study1== 1 || ///
  scatter bel_update prev_pos_bel if pos_ind == -1 & study1== 1, jitter(2) msize(vsmall) || /// 
  lfit bel_update prev_pos_bel  if pos_ind == -1 & study1== 1, by(ingroup, legend(off) ///
   note("") title(Experiment 1)) name(exp1) graphregion(fcolor(gs14)) /// 
  xtitle("experience previous round (received - expectated)" ) /// 
  ytitle("change in expectation (current - previous round)")  

scatter bel_update prev_pos_bel if pos_ind == 1 & study1== 0, jitter(2) msize(vsmall)|| /// 
  lfit bel_update prev_pos_bel  if pos_ind == 1 & study1== 0 || ///
  scatter bel_update prev_pos_bel if pos_ind == -1 & study1== 0, jitter(2) msize(vsmall) || /// 
  lfit bel_update prev_pos_bel  if pos_ind == -1 & study1== 0, by(ingroup, legend(off) ///
   note("") title(Experiment 2)) name(exp2) graphregion(fcolor(gs14)) /// 
  xtitle("experience previous round (received - expectated)" ) 
  
 graph combine exp1 exp2 , iscale(0.8) ycommon

****Figure 3

preserve 
collapse action belief (semean) sea = action seb = belief, by(round ingroup)
gen ula = action + 1.96 * sea
gen lla = action - 1.96 * sea
gen ulb = belief + 1.96 * seb
gen llb = belief - 1.96 * seb

replace round = round - .1 if ingroup == 1
replace round = round + .1 if ingroup == 0

graph drop _all
twoway  line action round if ingroup == 1 & round < 10.5 || line action round if ///
 ingroup == 0  & round < 10.5 || ///
 line action round if ingroup == 1 & round > 10.5 , lcolor(navy)|| ///
 line action round if ingroup == 0  & round > 10.5 , lcolor(maroon) || ///
 rcap ula lla round , lwidth(vthin) lcolor(gs5) legend(lab(1 "ingroup") ///
  lab(2 "outgroup") lab(5 "95%CI") order(1 2 5) rows(3) position(0) bplacement(sw)) ///
  ytitle(contribution (Taler)) xtitle(round) name(contr_dev) title(Contribution) graphregion(fcolor(gs14)) 
  
twoway  line belief round if ingroup == 1 & round < 10.5 || line belief round if ///
 ingroup == 0  & round < 10.5 || ///
 line belief round if ingroup == 1 & round > 10.5 , lcolor(navy)|| ///
 line belief round if ingroup == 0  & round > 10.5 , lcolor(maroon) || ///
 rcap ulb llb round , lwidth(vthin) lcolor(gs5) legend(off) ///
   ytitle(expectation (Taler)) xtitle(round) name(exp_dev) title(Expectation) graphregion(fcolor(gs14)) 
  
graph combine contr_dev exp_dev
restore

***Figure 4

preserve 
collapse action belief (semean) sea = action seb = belief, by(round session ingroup)
twoway  line action round if ingroup == 1 & round < 10.5 , by(session)|| line action round if ///
ingroup == 0  & round < 10.5  || ///
line action round if ingroup == 1 & round > 10.5 , lcolor(navy)|| ///
line action round if ingroup == 0  & round > 10.5 , lcolor(maroon)  legend(lab(1 "ingroup") lab (2 "outgroup")) legend(ring(1) position(2))
restore

***control for previous win
xi3: reg action ingroup lab condition lag_win, cluster (vpn)
xi3: reg belief ingroup lab condition lag_win, cluster (vpn)

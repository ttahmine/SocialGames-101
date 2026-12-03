********************************************************************************
********************************************************************************
** Race for Power                                                             **
** -----------                                                                **
** Angela Dorough, Andreas Gloeckner & Borah Lee                               **
** 																			  **
**                       													  **
** last changed: 27/06/2016      							                  **
**							                                           		  **
**							                                           		  **
********************************************************************************
********************************************************************************

/* Data handling  

********************************************************************************
***************************************Insheet Data*****************************
********************************************************************************

cd "C:\Users\DorroughAng\Desktop\JBDM Revision\Experiment 1\Data\Raw Data"

clear
insheet using Session1Raise1.csv, tab
gen session = 1
gen part = 1
gen unequalP = 1
gen restart = 0
save s1p1 , replace
clear

insheet using Session1Raise2.csv, tab
gen session = 1
gen part = 2
gen unequalP = 0
gen restart = 0
save s1p2 , replace
clear

insheet using Session2Raise_var1.csv, tab
gen session = 2
gen part = 1
gen unequalP = 0
gen restart = 0
save s2p1 , replace
clear

insheet using Session2Raise.csv, tab
gen session = 2
gen part = 2
gen unequalP = 1
gen restart = 0
save s2p2 , replace
clear

insheet using Session2dieZweite.csv, tab
gen session = 2
gen part = 2
gen unequalP = 1
gen restart = 1
save s2p2e , replace
clear

insheet using Session3Race1.csv, tab
gen session = 3
gen part = 1
gen unequalP = 1
gen restart = 0
save s3p1 , replace
clear

insheet using Session3Kontrolle2.csv, tab
gen session = 3
gen part = 2
gen unequalP = 0
gen restart = 0
save s3p2 , replace
clear

insheet using Session3Kontrolle21.csv, tab
gen session = 3
gen part = 2
gen unequalP = 0
gen restart = 1
save s3p2e , replace
clear

insheet using Session4Raise2.csv, tab
gen session = 4
gen part = 2
gen unequalP = 1
gen restart = 0
save s4p1 , replace
clear

insheet using Session4Kontrolle1.csv, tab
gen session = 4
gen part = 1
gen unequalP = 0
gen restart = 0
save s4p2 , replace
clear

insheet using Session4Kontrolle11.csv, tab
gen session = 4
gen part = 1
gen unequalP = 0
gen restart = 1
save s4p2e , replace
clear

insheet using Session5Raise1.csv, tab
gen session = 5
gen part = 1
gen unequalP = 1
gen restart = 0
save s5p1 , replace
clear

insheet using Session5Kontrolle2.csv, tab
gen session = 5
gen part = 2
gen unequalP = 0
gen restart = 0
save s5p2 , replace
clear

insheet using Session5Kontrolle21.csv, tab
gen session = 5
gen part = 2
gen unequalP = 0
gen restart = 1
save s5p2e , replace
clear

insheet using Session6Race2.csv, tab
gen session = 6
gen part = 2
gen unequalP = 1
gen restart = 0
save s6p1 , replace
clear

insheet using Session6Race21.csv, tab
gen session = 6
gen part = 2
gen unequalP = 1
gen restart = 1
save s6p1e , replace
clear

insheet using Session6Kontrolle1.csv, tab
gen session = 6
gen part = 1
gen unequalP = 0
gen restart = 0
save s6p2 , replace
clear

insheet using Session6Kontrolle11.csv, tab
gen session = 6
gen part = 1
gen unequalP = 0
gen restart = 1
save s6p2e , replace
clear

insheet using Session7Raise1.csv, tab
gen session = 7
gen part = 1
gen unequalP = 1
gen restart = 0
save s7p1 , replace
clear

insheet using Session7Kontrolle2.csv, tab
gen session = 7
gen part = 2
gen unequalP = 0
gen restart = 0
save s7p2 , replace
clear

insheet using Session7Kontrolle21.csv, tab
gen session = 7
gen part = 2
gen unequalP = 0
gen restart = 1
save s7p2e , replace
clear

insheet using Session8Raise2.csv, tab
gen session = 8
gen part = 2
gen unequalP = 1
gen restart = 0
save s8p1 , replace
clear

insheet using Session8Kontrolle1.csv, tab
gen session = 8
gen part = 1
gen unequalP = 0
gen restart = 0
save s8p2 , replace
clear

insheet using Session9Race1.csv, tab
gen session = 9
gen part = 1
gen unequalP = 1
gen restart = 0
save s9p1 , replace
clear

insheet using Session9Kontrolle2.csv, tab
gen session = 9
gen part = 2
gen unequalP = 0
gen restart = 0
save s9p2 , replace
clear

use s1p1
append using s1p2.dta, force
append using s2p1.dta, force
append using s2p2.dta, force
append using s2p2e.dta, force
append using s3p1.dta, force
append using s3p2.dta, force
append using s3p2e.dta, force
append using s4p1.dta, force
append using s4p2.dta, force
append using s4p2e.dta, force
append using s5p1.dta, force
append using s5p2.dta, force
append using s5p2e.dta, force
append using s6p1.dta, force
append using s6p1e.dta, force
append using s6p2.dta, force
append using s6p2e.dta, force
append using s7p1.dta, force
append using s7p2.dta, force
append using s7p2e.dta, force
append using s8p1.dta, force
append using s8p2.dta, force
append using s9p1.dta, force
append using s9p2.dta, force

*** Replace orally reported contributions and punishment of one group in session 6 
replace contribution10 = 20 if _n == 165
replace contribution10 = 20 if _n == 166
replace contribution10 = 20 if _n == 167
replace contribution10 = 20 if _n == 168
forvalues x = 1/4 {
replace punishtob`x'10 = 0 if _n == 165
replace punishtob`x'10 = 0 if _n == 166
replace punishtob`x'10 = 0 if _n == 167
replace punishtob`x'10 = 0 if _n == 168
}

*** Replace vpn code of one group in session 7 
replace vpn = 710 if _n == 193
replace vpn = 711 if _n == 194
replace vpn = 706 if _n == 195
replace vpn = 707 if _n == 196

drop contribution rolle position
drop if contribution10 == .
replace vpn = 906 if vpn == 908 & username =="S6"
replace group = 5 if session ==3 & part ==2 & group == 1 & restart ==1
replace group = 5 if session ==4 & part ==1 & group == 1 & restart ==1
replace group = 5 if session ==6 & part ==1 & group == 1 & restart ==1
replace group = 5 if session ==6 & part ==2 & group == 1 & restart ==1

drop if part==2

save cont_all.dta, replace

***insheet personality data

clear
insheet using "Online-Daten.csv" , delimiter(";")

gen risk_aversionHL = 0
forvalues x = 1/10 {
replace risk_aversionHL = risk_aversionHL + 1 if lott`x'a == 1
}
tab risk_aversionHL

gen LossAversion = 0
forvalues x = 1/6 {
replace LossAversion = LossAversion + 1 if munz`x'ab == 1
}
tab LossAversion


rename risk risikobereitschaft
gen male = 1 if dupl1_v_45 == 1
replace male = 0 if dupl1_v_45 == 2
rename dupl1_v_46 age   
rename  dupl1_v_47 occupation
label define occupation 1 "Angestellter" 2 "Selbstständige" 3 "Leitende Angestellte" 4 "Schüler/Studenten" 5 "Sonstige"
label value occupation occupation

alpha  stat1- stat7, item detail reverse(stat3) gen(statusorientierung)
alpha  dom1- dom7, item detail asis gen(dominanzo)
alpha  erw1- erw7 , item detail reverse(erw2) gen(erwerbso)
alpha  wett1- wett7, item detail reverse(wett4) gen(wettbewo)
alpha  mach1- mach20, item detail reverse(mach3 mach4 mach6 mach7 mach9 mach10 mach11 mach14 mach16 mach17) gen(mach_total)
alpha  paq1- paq16 , gen(paq_total)
alpha  paq1 paq3 paq7 paq10  paq11 paq12 paq13 paq16  , item detail reverse(paq10) gen(maskulin)
alpha  paq2 paq4 paq5 paq6  paq8 paq9 paq14 paq15  , item detail reverse(paq4) gen(feminine)

matrix MSVO = [ 85,85,85,76,85,68,85,59,85,50,85,41,85,33,85,24,85,15 \ 85,15,87,19,89,24,91,28,93,33,94,37,96,41,98,46,100,50 \ ///
 50,100,54,98,59,96,63,94,68,93,72,91,76,89,81,87,85,85 \ 50,100,54,89,59,79,63,68,68,58,72,47,76,36,81,26,85,15 \ ///
 100,50,94,56,88,63,81,69,75,75,69,81,63,88,56,94,50,100 \ 100,50,98,54,96,59,94,63,93,68,91,72,89,76,87,81,85,85]

gen SVOself = 0
gen SVOother = 0
forvalues x = 1/6 { 
   replace SVOself = SVOself + MSVO[`x' , (1 + (svo`x'-1)*2)]
   replace SVOother =SVOother +  MSVO[`x' , (2 + (svo`x'-1)*2)]
}

replace SVOself = SVOself / 6 
replace SVOother = SVOother / 6

gen SVOangle =  (atan((SVOother-50) / (SVOself-50))) *360 / (2*_pi) 

save pers ,replace

***insheet 2D 4D 

clear
insheet using "2D_4D.csv" , delimiter(";")
save 2d4d, replace

********************************************************************************
************* Merging of all the files and generating new variables*************
********************************************************************************
clear 
use cont_all
merge 1:1 vpn using "2d4d"
drop _merge
merge 1:1 vpn using "pers"
drop _merge


drop disptotal earnings
drop pl100 - plstring
drop i j endowment
drop costpunishment 
drop punishtob1 punishtob2 punishtob3 punishtob4

forvalues x = 1/10 {
 rename punishtob1`x' punishtob1_`x' 
 rename punishtob2`x' punishtob2_`x' 
 rename punishtob3`x' punishtob3_`x' 
 rename punishtob4`x' punishtob4_`x' 
}

****drop participants that did not show up for the lab-part
drop if group == .


***drop variables that are not needed for the analyses

drop rand
drop  runde- v142
drop  _continue31-  v118 
drop tester - v_818
drop  v121- v117
drop punishfromothers part restart lfdn race_code svo1- svo12 mach1- risikobereitschaft
drop v1 v2 dupl1_v_45 risk_aversionHL LossAversion mach_total paq_total maskulin feminine SVOself SVOother SVOangle handig- problem
drop browser- szenario4reue
reshape long contribution rolle position punishtob1_ punishtob2_ punishtob3_ punishtob4_, i(vpn) j(round)

***generate new variables 

gen strongp = 0
replace strongp = 1 if rolle == "A"

gen contr_b1 = contribution if role == "B1"
gen contr_b2 = contribution if role == "B2"
gen contr_b3 = contribution if role == "B3"
gen contr_b4 = contribution if role == "B4"
bysort group session round: egen cont_b1 = max(contr_b1)
bysort group session round: egen cont_b2 = max(contr_b2)
bysort group session round: egen cont_b3 = max(contr_b3)
bysort group session round: egen cont_b4 = max(contr_b4)
drop contr_b1 contr_b2 contr_b3 contr_b4

rename punishtob1_ punishtob1
rename punishtob2_ punishtob2
rename punishtob3_ punishtob3
rename punishtob4_ punishtob4

gen punish_given = punishtob1 + punishtob2 + punishtob3 + punishtob4
gen punish_inflicted = punishtob1 + punishtob2 +  punishtob3 + punishtob4 if strongp==0
replace punish_inflicted = 4*(punishtob1 + punishtob2 +  punishtob3 + punishtob4) if strongp==1

forvalues x = 1/4 {
 gen punish_valuetob`x' = punishtob`x' if rolle == "B" | rolle == ""
 replace punish_valuetob`x' = punishtob`x' *4 if rolle == "A"
}

forvalues x = 1/4 {
bysort group session round: egen punish_rec_b`x' = sum(punish_valuetob`x') 
}

gen punishment_received = punish_rec_b1 if role == "B1"
replace punishment_received = punish_rec_b2 if role == "B2"
replace punishment_received = punish_rec_b3 if role == "B3"
replace punishment_received = punish_rec_b4 if role == "B4"

****group variables 

gen contribution_total = cont_b1 + cont_b2  + cont_b3 + cont_b4 
gen earning = contribution_total * .4

gen round_win = 20 - contribution + earning - punishment_received - punish_given

gen total_group = session * 100 + group

gen playerB = 0
replace playerB = 1 if unequalP == 0 | strongp == 0

sort vpn round

bysort vpn: gen contribution_other = contribution_total-contribution

drop username posall occupation punish_valuetob1- punish_rec_b4 playerB rolle punishtob1 punishtob2 punishtob3 punishtob4 earning contribution_total

***rename variables 

rename erw1 acq1
rename erw2 acq2
rename erw3 acq3
rename erw4 acq4
rename erw5 acq5
rename erw6 acq6
rename erw7 acq7
rename erwerbso acquis

rename wett1 comp1
rename wett2 comp2
rename wett3 comp3
rename wett4 comp4
rename wett5 comp5
rename wett6 comp6
rename wett7 comp7
rename wettbewo compet

rename statusorientierung status
rename dominanzo dominance
rename vpn subject
rename male gender

save "C:\Users\DorroughAng\Desktop\JBDM Revision\Experiment 1\Data\race_for_power_study1", replace

*/

**************************************************************************************************************************************************************
****************************** Analysis --- please start from here********************************************************************************************
****************************** Analyses as reported in "Race for Power in Public Good Games with unequal, unstable Punishment Power"**************************
**************************************************************************************************************************************************************

clear
cd "C:\Users\DorroughAng\Desktop\JBDM Revision\Experiment 1\Data"
use race_for_power_study1.dta

export excel using "race_for_power_study1_clean", firstrow(variables) replace

****** participant details********

summarize age
count if gender ==1

**** Limit of 5 punishment points in one round (footnote 4)

count if punish_given == 5 & strongp==1

***Figure 1


lgraph contribution round unequalP, title(Contribution) ylabel(5(5)20) ytitle(points) saving (contribution, replace) legend(order (1 2) label (1 "Equal, stable punishment") label (2 "Unequal, unstable punishment" )col (1) ) loptions(1 lcolor(gs7) mcolor (gs7) lpattern (dash); 0 lcolor (gs2) mcolor (gs2) )  graphregion(color(white))

lgraph punish_given round unequalP,  title(Punishment) ylabel(0(1)5) ytitle(points) saving (punishment, replace) legend(order (1 2) label (1 "Equal, stable punishment") label (2 "Unequal, unstable punishment" )col (1) ) loptions(1 lcolor(gs7) mcolor (gs7) lpattern (dash); 0 lcolor (gs2) mcolor (gs2) ) graphregion(color(white))

lgraph round_win round unequalP,  title(Round Win) ylabel(10(5)32) ytitle(points) saving (roundwin, replace) legend(order (1 2) label (1 "Equal, stable punishment") label (2 "Unequal, unstable punishment" )col (1) ) loptions(1 lcolor(gs7) mcolor (gs7) lpattern (dash); 0 lcolor (gs2) mcolor (gs2) ) graphregion(color(white))

grc1leg contribution.gph punishment.gph roundwin.gph, rows (2) name (behavior_all, replace) position(4) ring(0) graphregion(color(white)) ti("Fig. 1", position(11)) 

graph export figure1.tif, replace

**** OLS regressions (Table 2)

gen equal=0
replace equal=1 if unequalP==0

eststo clear
xi3: reg punish_given contribution_other equal strongp round, cluster (total_group)
eststo
xi3: reg contribution equal strongp round, cluster (total_group)
eststo
xi3: reg round_win equal strongp round, cluster (total_group)
eststo
esttab using study1.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r 


***punishment inflicted of strong players 

xi3: reg punish_inf contribution_other equal strongp round, cluster (total_group)

***weak players in different conditions

xi3: reg punish_given contribution_other unequalP round if strongp==0, cluster (total_group)


***check for tobit (footnote 5)
xi3: tobit contribution unequalP strongp round, cluster (total_group) ll(0) ul(20)
xi3: tobit round_win unequalP strongp round, cluster (total_group) ll(0) ul (44)

xi3: reg punish_inf contribution_other unequalP strongp round, cluster (total_group)


**** Non-Parametrical Test (footnote 5)

gen pun_b1 = punish_given if role == "B1"
gen pun_b2 = punish_given if role == "B2"
gen pun_b3 = punish_given if role == "B3"
gen pun_b4 = punish_given if role == "B4"
bysort group session round: egen puni_b1 = max(pun_b1)
bysort group session round: egen puni_b2 = max(pun_b2)
bysort group session round: egen puni_b3 = max(pun_b3)
bysort group session round: egen puni_b4 = max(pun_b4)
gen average_pun= (puni_b1+ puni_b2+ puni_b3+ puni_b4)/4

egen averageround=total(average_pun), by(subject)

ranksum averageround if role == "B1"&round==1, by(unequalP)

***reliability and variability of Achievement motivations

alpha  stat1- stat7, item detail reverse(stat3) 
summarize status
alpha  dom1- dom7, item detail asis 
summarize dominance
alpha  acq1- acq7 , item detail reverse(acq2) 
summarize acquis
alpha  comp1- comp7, item detail reverse(comp4) 
summarize compet

*****factor analysis

factor stat1- comp7 if round==1, mineigen(1)
rotate, normalize

***personality

eststo clear
xi3: reg contribution dominance status compet acquis unequalP round, cluster(total_group) 
eststo
xi3: reg punish_given contribution_other dominance status compet acquis unequalP round, cluster(total_group) 
eststo
esttab using personality_gesamt.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r

***gender

eststo clear
xi3: reg punish_given contribution_other equal strongp round gender, cluster (total_group)
eststo
xi3: reg contribution equal strongp round gender, cluster (total_group)
eststo
xi3: reg round_win equal strongp round gender, cluster (total_group)
eststo
esttab using behavior_all2.rtf, ar2 label star(+ .10 * .05 ** .01 *** .001) compress r 



********************************************************************************
********************************************************************************
** A cross-national analysis of sex differences in prisoner’s dilemma games   **            			
** -----------                                                                **
** Angela Dorough & Andreas Gloecker                                          **
** 																			  **
**                       													  **
** last changed: 10/09/2018    							                      **
**							                                           		  **
**							                                           		  **
********************************************************************************
********************************************************************************

********************************************************************************
*************************************** Insheet Data ***************************
********************************************************************************
clear
cd "C:\Users\DorroughAng\Dropbox\Gender Papier\Submission to British Journal of Social Psychology\Revision\Data"

********************************************************************************
*************************************** Insheet Data ***************************
********************************************************************************

**** Hofstede Data from https://www.hofstede-insights.com/product/compare-countries/

**********************************************************************************

**** the following country labels are used: 

***7 "Venezuela" 
***8 "Russia" 
***9 "Chile" 
***10 "Austria" 
***11 "Australia" 
***12 "England" 

******************************************************************insheet Subsample 1 ***************************************
**************************insheet Russia******************************************
clear
insheet using Russia_final.csv,delimiter(";")
gen givefrom = 8

rename give_russia transfer8
rename give_austria transfer10
rename give_venezuela transfer7
rename give_chile transfer9
rename give_england transfer12
rename give_australia transfer11
rename give_random transfer13

rename get_russia expectation8
rename get_austria expectation10
rename get_venezuela expectation7
rename get_chile expectation9
rename get_england expectation12
rename get_australia expectation11
rename get_random expectation13

gen powerdistance = 93
gen individualism = 39
gen masculinity = 36
gen uncertainty = 95
gen longterm = 81

save russia, replace

********************************insheet Austria*********************************

clear
insheet using Austria_final.csv,delimiter(";")
gen givefrom = 10

rename give_russia transfer8
rename give_austria transfer10
rename give_venezuela transfer7
rename give_chile transfer9
rename give_england transfer12
rename give_australia transfer11
rename give_random transfer13

rename get_russia expectation8
rename get_austria expectation10
rename get_venezuela expectation7
rename get_chile expectation9
rename get_england expectation12
rename get_australia expectation11
rename get_random expectation13

gen powerdistance = 11
gen individualism = 55
gen masculinity = 79
gen uncertainty = 70
gen longterm = 60

save austria, replace


********************************insheet Venezuela*********************************

clear
insheet using Venezuela_final.csv,delimiter(";")
gen givefrom = 7

rename give_russia transfer8
rename give_austria transfer10
rename give_venezuela transfer7
rename give_chile transfer9
rename give_england transfer12
rename give_australia transfer11
rename give_random transfer13

rename get_russia expectation8
rename get_austria expectation10
rename get_venezuela expectation7
rename get_chile expectation9
rename get_england expectation12
rename get_australia expectation11
rename get_random expectation13

gen powerdistance = 81
gen individualism = 12
gen masculinity = 73
gen uncertainty = 76
gen longterm = 16

save venezuela, replace

********************************insheet Chile*********************************

clear
insheet using Chile_final.csv,delimiter(";")
gen givefrom = 9

rename give_russia transfer8
rename give_austria transfer10
rename give_venezuela transfer7
rename give_chile transfer9
rename give_england transfer12
rename give_australia transfer11
rename give_random transfer13

rename get_russia expectation8
rename get_austria expectation10
rename get_venezuela expectation7
rename get_chile expectation9
rename get_england expectation12
rename get_australia expectation11
rename get_random expectation13

gen powerdistance = 63
gen individualism = 23
gen masculinity = 28
gen uncertainty = 86
gen longterm = 31

save chile, replace

********************************insheet England*********************************

clear
insheet using England_final.csv,delimiter(";")
gen givefrom = 12

rename give_russia transfer8
rename give_austria transfer10
rename give_venezuela transfer7
rename give_chile transfer9
rename give_england transfer12
rename give_australia transfer11
rename give_random transfer13

rename get_russia expectation8
rename get_austria expectation10
rename get_venezuela expectation7
rename get_chile expectation9
rename get_england expectation12
rename get_australia expectation11
rename get_random expectation13

gen powerdistance = 35
gen individualism = 89
gen masculinity = 66
gen uncertainty = 35
gen longterm = 51

save england, replace

********************************insheet Australia*********************************

clear
insheet using Australia_final.csv,delimiter(";")
gen givefrom = 11

rename give_russia transfer8
rename give_austria transfer10
rename give_venezuela transfer7
rename give_chile transfer9
rename give_england transfer12
rename give_australia transfer11
rename give_random transfer13

rename get_russia expectation8
rename get_austria expectation10
rename get_venezuela expectation7
rename get_chile expectation9
rename get_england expectation12
rename get_australia expectation11
rename get_random expectation13

gen powerdistance = 36
gen individualism = 90
gen masculinity = 61
gen uncertainty = 51
gen longterm = 21

save australia, replace

*************************************************************************** Merge Data from second study *****************************

use russia 
append using austria.dta, force
append using venezuela.dta, force
append using chile.dta, force
append using england.dta, force
append using australia.dta, force

**** drop variables not used for analyses
**** unipark data such as time and page identifier or browser, and data with no variation (e.g. informed consent which was given by all participants)
**** drop variables that will be not analyzed within this re-analysis (education, family, attribute ratings,...)
drop lfdn- informed_consent
drop familiy_status- rnd_pg_3417383
drop family_status- control_4_2_help
drop favoritepartner- rnd_pg_3416328

drop if age > 100

**** generate study and participant identifiers

gen subsample2=0
gen participant = _n

*** reshape long 

reshape long transfer expectation, i(participant) j(giveto)

**********values of 0 not possible in unipark, therefore they have been coded as 1

replace transfer=0 if transfer==1
replace expectation=0 if expectation==1

**** generate net_transfer as a measure of pro-sociality

gen net_transfer = transfer-expectation

save subsample1, replace
export excel using "subsample1_clean", sheetreplace firstrow(variables)

**************************************************************************insheet data from second study **********************************************************
**********************************************************************************

**** the following country labels are used: 
***1 "Mexico" 
***2 "Japan" 
***3 "Germany" 
***4 "Israel" 
***5 "India" 
***6 "Usa" 

********************************insheet Germany*********************************

clear
insheet using Deutschland.csv,delimiter(";")
gen givefrom = 3

rename v_2 sex 
rename v_3 age

rename v_17  transfer13
rename v_177 transfer1
rename v_179 transfer2
rename v_183 transfer3
rename v_181 transfer4
rename v_207 transfer5
rename v_187 transfer6

rename v_18 expectation13
rename v_178 expectation1
rename v_180 expectation2
rename v_184 expectation3
rename v_182 expectation4
rename v_208 expectation5
rename v_188 expectation6

gen powerdistance = 35
gen individualism = 67
gen masculinity = 66
gen uncertainty = 65
gen longterm = 83
gen indulgence = 40

save Germany, replace

***********************************insheet USA**************************+

clear
insheet using USA.csv,delimiter(";")
gen givefrom = 6

rename v_2 sex 
rename v_3 age

rename v_17  transfer13
rename v_177 transfer1
rename v_179 transfer2
rename v_183 transfer3
rename v_181 transfer4
rename v_207 transfer5
rename v_187 transfer6

rename v_18 expectation13
rename v_178 expectation1
rename v_180 expectation2
rename v_184 expectation3
rename v_182 expectation4
rename v_208 expectation5
rename v_188 expectation6

gen powerdistance = 40
gen individualism = 91
gen masculinity = 62
gen uncertainty = 46
gen longterm = 26
gen indulgence = 68

save USA, replace

**********************************insheet Mexico********************
clear
insheet using Mexiko.csv,delimiter(";")
gen givefrom = 1

rename v_2 sex 
rename v_3 age

rename v_17  transfer13
rename v_177 transfer1
rename v_179 transfer2
rename v_183 transfer3
rename v_181 transfer4
rename v_207 transfer5
rename v_187 transfer6

rename v_18 expectation13
rename v_178 expectation1
rename v_180 expectation2
rename v_184 expectation3
rename v_182 expectation4
rename v_208 expectation5
rename v_188 expectation6

gen powerdistance = 81
gen individualism = 30
gen masculinity = 69
gen uncertainty = 82
gen longterm = 24
gen indulgence = 97

save Mexico, replace

*********************************insheet Japan*************
clear
insheet using Japan.csv, delimiter (";")
gen givefrom = 2

rename v_2 sex 
rename v_3 age

rename v_17  transfer13
rename v_177 transfer1
rename v_179 transfer2
rename v_183 transfer3
rename v_181 transfer4
rename v_207 transfer5
rename v_187 transfer6

rename v_18 expectation13
rename v_178 expectation1
rename v_180 expectation2
rename v_184 expectation3
rename v_182 expectation4
rename v_208 expectation5
rename v_188 expectation6

gen powerdistance = 54
gen individualism = 46
gen masculinity = 95
gen uncertainty = 92
gen longterm = 88
gen indulgence = 42

save Japan, replace 

*********************************insheet Japan*************

clear 
insheet using Indien.csv, delimiter (";")
gen givefrom = 5
rename v_2 sex 
rename v_3 age

rename v_17  transfer13
rename v_177 transfer1
rename v_179 transfer2
rename v_183 transfer3
rename v_181 transfer4
rename v_207 transfer5
rename v_187 transfer6

rename v_18 expectation13
rename v_178 expectation1
rename v_180 expectation2
rename v_184 expectation3
rename v_182 expectation4
rename v_208 expectation5
rename v_188 expectation6

gen powerdistance = 77
gen individualism = 48
gen masculinity = 56
gen uncertainty = 40
gen longterm = 51
gen indulgence = 26

save India, replace

**************************Insheet Israel

clear 
insheet using Israel.csv, delimiter (";")
gen givefrom = 4
rename v_2 sex 
rename v_3 age

rename v_17  transfer13
rename v_177 transfer1
rename v_179 transfer2
rename v_183 transfer3
rename v_181 transfer4
rename v_207 transfer5
rename v_187 transfer6

rename v_18 expectation13
rename v_178 expectation1
rename v_180 expectation2
rename v_184 expectation3
rename v_182 expectation4
rename v_208 expectation5
rename v_188 expectation6

gen powerdistance = 13
gen individualism = 54
gen masculinity = 47
gen uncertainty = 81
gen longterm = 38
gen indulgence =.

save Israel, replace

*************************************************************************** Merge Data from second study *****************************

use Israel
append using India.dta, force
append using Japan.dta, force
append using USA.dta, force
append using Germany.dta, force
append using Mexico.dta, force


**** drop variables not used for analyses
**** unipark data such as time and page identifier or browser, and data with no variation (e.g. informed consent which was given by all participants)
**** drop variables that will be not analyzed within this re-analysis (education, family, attribute ratings,...)
drop lfdn- p_0001
drop v_4- v_348
drop v_360 v_362 v_363 v_364 v_365 v_367 v_370 v_371
drop v_40- rnd_pg_3401793
drop v_419- rnd_pg_3361659

*** drop if age is > 100

drop if age > 100

**** generate study and participant identifiers

gen subsample2=1
gen participant = _n+1202

*** reshape long 

reshape long transfer expectation, i(participant) j(giveto)

**********values of 0 not possible in unipark, therefore they have been coded as 1

replace transfer=0 if transfer==1
replace expectation=0 if expectation==1

**** generate net_transfer as a measure of pro-sociality

gen net_transfer = transfer-expectation


save subsample2, replace
export excel using "subsample2_clean", sheetreplace firstrow(variables)



*********************************************************************************************************************
*************************************************************************** Merge Data from both data sets*****************************
********************************************************************************************************************

clear
use subsample1
append using subsample2.dta, force

*** generate ingroup indicator

gen ingroup = 0
replace ingroup = 1 if givefrom==giveto

save gender_all, replace
export excel using "gender_all", sheetreplace firstrow(variables)

***********************************************************************************************************************************************************
*******************************************************************start analyses from here****************************************************************
***********************************************************************************************************************************************************

clear
cd "C:\Users\DorroughAng\Dropbox\Gender Papier\Submission to British Journal of Social Psychology\Revision\Data"

import excel "C:\Users\DorroughAng\Dropbox\Gender Papier\Submission to British Journal of Social Psychology\Revision\Data\gender_all.xls", sheet("Sheet1") firstrow


************************************* participant characteristics

bysort givefrom: summarize age
summarize age if givefrom == 1 & sex == 2
*** etc. for all countries


**** Figures 1-3 (Expectations, Transfers, Net-Transfers)

gen male = 0
replace male = 1 if sex ==1 

**** Figure 1
preserve
quietly regress transfer male if givefrom==1, cluster (participant)
estimates store Mexico
quietly regress transfer male if givefrom==2, cluster (participant)
estimates store Japan
quietly regress transfer male if givefrom==3, cluster (participant)
estimates store Germany
quietly regress transfer male if givefrom==4, cluster (participant)
estimates store Israel
quietly regress transfer male if givefrom==5, cluster (participant)
estimates store India
quietly regress transfer male if givefrom==6, cluster (participant)
estimates store USA
quietly regress transfer male if givefrom==7, cluster (participant)
estimates store Venezuela
quietly regress transfer male if givefrom==8, cluster (participant)
estimates store Russia
quietly regress transfer male if givefrom==9, cluster (participant)
estimates store Chile
quietly regress transfer male if givefrom==10, cluster (participant)
estimates store Austria
quietly regress transfer male if givefrom==11, cluster (participant)
estimates store Australia
quietly regress transfer male if givefrom==12, cluster (participant)
estimates store England
quietly regress transfer male, cluster (participant)
estimates store Overall

coefplot (Mexico) (Japan) (Germany) (India) (Israel) (USA) (Venezuela) (Russia) (Chile) (Austria) (Australia) (England)(Overall), drop(_cons) omitted baselevels xline(0) ///
 aseq swapnames mcolor (black) ciopts(lcolor(black)) mlabel format(%9.2f) mlabpos(7) title(Difference in Transfer, color(black)) graphregion(color(white)) ///
 leg(off) mlabcolor(black) mfcolor(white) xtitle ("Difference in Transfer (Male-Female)") xlabel(-6(6)18)
graph export Figure1.tif, replace 
graph save transfer, replace
restore

 **** Figure 2
 
preserve
quietly regress expect male if givefrom==1, cluster (participant)
estimates store Mexico
quietly regress expect male if givefrom==2, cluster (participant)
estimates store Japan
quietly regress expect male if givefrom==3, cluster (participant)
estimates store Germany
quietly regress expect male if givefrom==4, cluster (participant)
estimates store Israel
quietly regress expect male if givefrom==5, cluster (participant)
estimates store India
quietly regress expect male if givefrom==6, cluster (participant)
estimates store USA
quietly regress expect male if givefrom==7, cluster (participant)
estimates store Venezuela
quietly regress expect male if givefrom==8, cluster (participant)
estimates store Russia
quietly regress expect male if givefrom==9, cluster (participant)
estimates store Chile
quietly regress expect male if givefrom==10, cluster (participant)
estimates store Austria
quietly regress expect male if givefrom==11, cluster (participant)
estimates store Australia
quietly regress expect male if givefrom==12, cluster (participant)
estimates store England
quietly regress expect male, cluster (participant)
estimates store Overall

coefplot (Mexico) (Japan) (Germany) (India) (Israel)(USA) (Venezuela) (Russia) (Chile) (Austria) (Australia) (England) (Overall), drop(_cons) omitted baselevels xline(0) ///
 aseq swapnames mcolor (black) ciopts(lcolor(black)) mlabel format(%9.2f) mlabpos(7) title(Difference in Expectation, color(black)) graphregion(color(white)) ///
 leg(off) mlabcolor(black) mfcolor(white) xtitle ("Difference in Expectation (Male-Female)") xlabel(-6(6)18)
graph export Figure2.tif, replace 
restore

 **** Figure 3

preserve
quietly regress net_transfer male if givefrom==1, cluster (participant)
estimates store Mexico
quietly regress net_transfer male if givefrom==2, cluster (participant)
estimates store Japan
quietly regress net_transfer male if givefrom==3, cluster (participant)
estimates store Germany
quietly regress net_transfer male if givefrom==4, cluster (participant)
estimates store Israel
quietly regress net_transfer male if givefrom==5, cluster (participant)
estimates store India
quietly regress net_transfer male if givefrom==6, cluster (participant)
estimates store USA
quietly regress net_transfer male if givefrom==7, cluster (participant)
estimates store Venezuela
quietly regress net_transfer male if givefrom==8, cluster (participant)
estimates store Russia
quietly regress net_transfer male if givefrom==9, cluster (participant)
estimates store Chile
quietly regress net_transfer male if givefrom==10, cluster (participant)
estimates store Austria
quietly regress net_transfer male if givefrom==11, cluster (participant)
estimates store Australia
quietly regress net_transfer male if givefrom==12, cluster (participant)
estimates store England
quietly regress net_transfer male, cluster (participant)
estimates store Overall

*** assign labels

label define givefrom 1 "Mexico" 2 "Japan" 3 "Germany" 4 "Israel" 5 "India" 6 "Usa" 7 "Venezuela" 8 "Russia" 9 "Chile" 10 "Austria" 11 "Australia" 12 "England" 13 "random"
label value givefrom givefrom

label define giveto 1 "Mexico" 2 "Japan" 3 "Germany" 4 "Israel" 5 "India" 6 "Usa" 7 "Venezuela" 8 "Russia" 9 "Chile" 10 "Austria" 11 "Australia" 12 "England" 13 "random"
label value giveto giveto

coefplot (Mexico) (Japan) (Germany) (India) (Israel)(USA) (Venezuela) (Russia) (Chile) (Austria) (Australia) (England) (Overall), drop(_cons) omitted baselevels xline(0) ///
 aseq swapnames mcolor (black) ciopts(lcolor(black)) mlabel format(%9.2f) mlabpos(7) title(Difference in Net-Transfer, color(black)) graphregion(color(white)) ///
 leg(off) mlabcolor(black) mfcolor(white) xtitle ("Difference in Net-Transfer (Male-Female)") 
graph export Figure3.tif, replace 
restore

************************** overall analysis for transfers, transfers controlled for expectations, expectations, and net-transfers

*** center variables for OLS regression (to compare against the grand mean)

xi3: reg transfer male age e.givefrom e.giveto, cluster(participant)

center  _Igivefrom_2 
center  _Igivefrom_3
center  _Igivefrom_4
center  _Igivefrom_5
center  _Igivefrom_6
center  _Igivefrom_7
center  _Igivefrom_8
center  _Igivefrom_9
center  _Igivefrom_10
center  _Igivefrom_11
center  _Igivefrom_12

center _Igiveto_2
center _Igiveto_3
center _Igiveto_4
center _Igiveto_5
center _Igiveto_6
center _Igiveto_7
center _Igiveto_8
center _Igiveto_9
center _Igiveto_10
center _Igiveto_11
center _Igiveto_12
center _Igiveto_13

rename c__Igivefrom_2 fromMex
rename c__Igivefrom_3 fromJap
rename c__Igivefrom_4 fromIsr
rename c__Igivefrom_5 fromInd
rename c__Igivefrom_6 fromUSA
rename c__Igivefrom_7 fromVene
rename c__Igivefrom_8 fromRuss
rename c__Igivefrom_9 fromChile
rename c__Igivefrom_10 fromAustria
rename c__Igivefrom_11 fromAustralia
rename c__Igivefrom_12 fromEng

rename c__Igiveto_2 toMex
rename c__Igiveto_3 toJap
rename c__Igiveto_4 toIsr
rename c__Igiveto_5 toInd
rename c__Igiveto_6 toUSA
rename c__Igiveto_7 toVene
rename c__Igiveto_8 toRuss
rename c__Igiveto_9 toChile
rename c__Igiveto_10 toAustria
rename c__Igiveto_11 toAustralia
rename c__Igiveto_12 toEng
rename c__Igiveto_13 toRandom

center expectation
center age
center male 

char giveto [omit] 1
char givefrom [omit] 1

********** overall transfer and expectation differences based on aggregated ratings per individual
bysort participant: gen dec_no = _n

bysort participant: egen total_coop = sum(transfer)
gen average_coop = total_coop/7

ttest average_coop if dec_no == 1, by(sex)

********** overall transfer and expectation differences based on aggregated ratings per individual - without participants from the US
preserve
drop dec_no total_coop average_coop 
drop if givefrom == 6
bysort participant: gen dec_no = _n

bysort participant: egen total_coop = sum(transfer)
gen average_coop = total_coop/7

ttest average_coop if dec_no == 1, by(sex)
restore

********** overall transfer and expectation differences based on aggregated ratings per individual - without participants from Japan
preserve
drop dec_no total_coop average_coop 
drop if givefrom == 2
bysort participant: gen dec_no = _n

bysort participant: egen total_coop = sum(transfer)
gen average_coop = total_coop/7

ttest average_coop if dec_no == 1, by(sex)
restore

*** Table 1 main manuscript 

center ingroup

eststo clear
xi3: reg transfer c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg transfer c_expectation c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg transfer c_age c_male*c_ingroup fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng, cluster(participant)
eststo
xi3: reg expectation c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg net_transfer c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
esttab using gender.rtf , replace label compress ar2

*** same analysis without the USA 
preserve
drop if givefrom == 6 

eststo clear
xi3: reg transfer c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg transfer c_expectation c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg expectation c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg net_transfer c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
esttab using gender_without_usa.rtf , replace label compress ar2
restore

*********** results for own nation only*************

eststo clear
xi3: reg transfer c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng if givefrom==giveto, cluster(participant)
eststo
xi3: reg transfer c_expectation c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng if givefrom==giveto, cluster(participant)
eststo
xi3: reg expectation c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng if givefrom==giveto, cluster(participant)
eststo
xi3: reg net_transfer c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng if givefrom==giveto, cluster(participant)
eststo
esttab using gender_ingroup.rtf , replace label compress ar2

*** same analysis without the USA 

preserve
drop if givefrom == 6
eststo clear
xi3: reg transfer c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng if givefrom==giveto, cluster(participant)
eststo
xi3: reg transfer c_expectation c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng if givefrom==giveto, cluster(participant)
eststo
xi3: reg expectation c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng if givefrom==giveto, cluster(participant)
eststo
xi3: reg net_transfer c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng if givefrom==giveto, cluster(participant)
eststo
esttab using gender_ingroup_without_usa.rtf , replace label compress ar2
restore

******* interaction between ingroup and sex

eststo clear
xi3: reg transfer c_male*c_ingroup c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(individual)
eststo
xi3: reg transfer c_expectation c_male*c_ingroup c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(individual)
eststo
xi3: reg expectation c_male*c_ingroup c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(individual)
eststo
xi3: reg net_transfer c_male*c_ingroup c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(individual)
eststo
esttab using gender.rtf , replace label compress ar2

***** gender difference for random partner only 

eststo clear
xi3: reg transfer c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng if giveto==13, cluster(participant)
eststo
xi3: reg transfer c_expectation c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng if giveto==13, cluster(participant)
eststo
xi3: reg expectation c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng if giveto==13, cluster(participant)
eststo
xi3: reg net_transfer c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng if giveto==13, cluster(participant)
eststo
esttab using gender_random.rtf , replace label compress ar2

*** same analysis without the USA 
preserve
drop if givefrom == 6
eststo clear
xi3: reg transfer c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng if giveto==13, cluster(participant)
eststo
xi3: reg transfer c_expectation c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng if giveto==13, cluster(participant)
eststo
xi3: reg expectation c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng if giveto==13, cluster(participant)
eststo
xi3: reg net_transfer c_male c_age fromMex fromJap fromIsr fromInd fromVene fromRuss fromChile fromAustria fromAustralia fromEng if giveto==13, cluster(participant)
eststo
esttab using gender_random_without_usa.rtf , replace label compress ar2
restore

*************************************************same analyses controlled including study dummy************************************************+

center subsample2
eststo clear
xi3: reg transfer c_male*c_subsample2 c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg transfer c_expectation c_male*c_subsample2 c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg transfer c_male*c_subsample2 c_male*c_ingroup c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg expectation c_male*c_subsample2 c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
xi3: reg net_transfer c_male*c_subsample2 c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRandom, cluster(participant)
eststo
esttab using gender_sampleDummy.rtf , replace label compress ar2


**************************************************** heterogeneity of effect? 
************************************************** Heterogeneity chi-squared

preserve

gen number1 = 0
gen number2 = 0

**** 1 "Mexico" 2 "Japan" 3 "Germany" 4 "Israel" 5 "India" 6 "Usa" 7 "Venezuela" 8 "Russia" 9 "Chile" 10 "Austria" 11 "Australia" 12 "England" 

replace number1 = 201-105 if givefrom == 1 & male == 1
replace number2 = 105 if givefrom == 1 & male == 0

replace number1 = 200-104 if givefrom == 2 & male == 1
replace number2 = 104 if givefrom == 2 & male == 0

replace number1 = 209-109 if givefrom == 3 & male == 1
replace number2 = 109 if givefrom == 3 & male ==0

replace number1 = 202-105 if givefrom == 4 & male == 1
replace number2 = 105 if givefrom == 4 & male == 0

replace number1 = 215-99 if givefrom == 5 & male == 1
replace number2 = 99 if givefrom == 5 & male == 0

replace number1 = 200-103 if givefrom == 6 & male == 1
replace number2 = 103 if givefrom == 6 & male == 0

replace number1 = 200-97 if givefrom == 7 & male == 1
replace number2 = 97 if givefrom == 7 & male == 0

replace number1 = 200-89 if givefrom == 8 & male == 1
replace number2 = 89 if givefrom == 8 & male == 0

replace number1 = 201-103 if givefrom == 9 & male == 1
replace number2 = 103 if givefrom == 9 & male == 0

replace number1 = 200-97 if givefrom == 10 & male == 1
replace number2 = 97 if givefrom == 10 & male == 0

replace number1 = 200-100 if givefrom == 11 & male == 1
replace number2 = 100 if givefrom == 11 & male == 0

replace number1 = 201-100 if givefrom == 12 & male == 1
replace number2 = 100 if givefrom == 12 & male == 0

bysort givefrom: egen number11 = max(number1)
bysort givefrom: egen number22 = max(number2)

drop number1 number2 

rename number11 number1
rename number22 number2 

*** means and standard deviations corrected for depencies in error terms - transfer
mean transfer, over(givefrom male) cluster(participant)

gen se_transfer1 = 0
gen se_transfer2 = 0
replace se_transfer1 = 2.80448 if givefrom == 1 & male == 1
replace se_transfer2 = 2.39872 if givefrom == 1 & male == 0

replace se_transfer1 = 2.981437 if givefrom == 2 & male == 1
replace se_transfer2 = 2.316259 if givefrom == 2 & male == 0

replace se_transfer1 = 2.772298 if givefrom == 3 & male == 1
replace se_transfer2 = 2.434221 if givefrom == 3 & male == 0

replace se_transfer1 = 2.58639 if givefrom == 4 & male == 1
replace se_transfer2 = 2.480772 if givefrom == 4 & male == 0

replace se_transfer1 = 2.088787 if givefrom == 5 & male == 1
replace se_transfer2 = 2.121582 if givefrom == 5 & male == 0

replace se_transfer1 = 2.975976 if givefrom == 6 & male == 1
replace se_transfer2 = 2.805801 if givefrom == 6 & male == 0

replace se_transfer1 = 2.778237 if givefrom == 7 & male == 1
replace se_transfer2 = 2.655664 if givefrom == 7 & male == 0

replace se_transfer1 = 2.843848 if givefrom == 8 & male == 1
replace se_transfer2 = 3.003741 if givefrom == 8 & male == 0

replace se_transfer1 = 2.783008 if givefrom == 9 & male == 1
replace se_transfer2 = 2.159588 if givefrom == 9 & male == 0

replace se_transfer1 = 2.721101 if givefrom == 10 & male == 1
replace se_transfer2 = 2.523968 if givefrom == 10 & male == 0

replace se_transfer1 = 3.172003 if givefrom == 11 & male == 1
replace se_transfer2 = 3.040987 if givefrom == 11 & male == 0

replace se_transfer1 = 3.191333 if givefrom == 12 & male == 1
replace se_transfer2 = 2.789407 if givefrom == 12 & male == 0


gen sdtransfer1 = se_transfer1 * sqrt(number1)
gen sdtransfer2 = se_transfer2 * sqrt(number2)

gen meantransfer1 = 0
gen meantransfer2 = 0

replace meantransfer1 = 48.00595 if givefrom == 1 & male == 1
replace meantransfer2 = 43.31973 if givefrom == 1 & male == 0

replace meantransfer1 = 39.73214 if givefrom == 2 & male == 1
replace meantransfer2 = 28.4478 if givefrom == 2 & male == 0

replace meantransfer1 = 46.9 if givefrom == 3 & male == 1
replace meantransfer2 = 46.26474 if givefrom == 3 & male == 0

replace meantransfer1 = 53.56406 if givefrom == 4 & male == 1
replace meantransfer2 = 47.60544 if givefrom == 4 & male == 0

replace meantransfer1 = 39.44581 if givefrom == 5 & male == 1
replace meantransfer2 = 33.72294 if givefrom == 5 & male == 0

replace meantransfer1 = 48.7187 if givefrom == 6 & male == 1
replace meantransfer2 = 46.44938 if givefrom == 6 & male == 0

replace meantransfer1 = 46.76838 if givefrom == 7 & male == 1
replace meantransfer2 = 45.22828 if givefrom == 7 & male == 0

replace meantransfer1 = 43.32046 if givefrom == 8 & male == 1
replace meantransfer2 = 44.57464 if givefrom == 8 & male == 0

replace meantransfer1 = 42.66764 if givefrom == 9 & male == 1
replace meantransfer2 = 36.58807 if givefrom == 9 & male == 0

replace meantransfer1 = 46.32455 if givefrom == 10 & male == 1
replace meantransfer2 = 40.76583 if givefrom == 10 & male == 0

replace meantransfer1 = 48.02857 if givefrom == 11 & male == 1
replace meantransfer2 = 42.55714 if givefrom == 11 & male == 0

replace meantransfer1 = 47.96322 if givefrom == 12 & male == 1
replace meantransfer2 = 40.84286 if givefrom == 12 & male == 0

*** expectations and standard deviations corrected for depencies in error terms - transfer
mean expect, over(givefrom male) cluster(participant)

gen se_expect1 = 0
gen se_expect2 = 0

replace se_expect1 = 2.627313 if givefrom == 1 & male == 1
replace se_expect2 = 2.222088 if givefrom == 1 & male == 0

replace se_expect1 = 2.621489 if givefrom == 2 & male == 1
replace se_expect2 = 1.992791 if givefrom == 2 & male == 0

replace se_expect1 = 2.483044 if givefrom == 3 & male == 1
replace se_expect2 = 2.173887 if givefrom == 3 & male == 0

replace se_expect1 = 2.491776 if givefrom == 4 & male == 1
replace se_expect2 = 2.183105 if givefrom == 4 & male == 0

replace se_expect1 = 2.246863 if givefrom == 5 & male == 1
replace se_expect2 = 2.442795 if givefrom == 5 & male == 0

replace se_expect1 = 2.615588 if givefrom == 6 & male == 1
replace se_expect2 = 2.474079 if givefrom == 6 & male == 0

replace se_expect1 = 2.695223 if givefrom == 7 & male == 1
replace se_expect2 = 2.828731 if givefrom == 7 & male == 0

replace se_expect1 = 2.805776 if givefrom == 8 & male == 1
replace se_expect2 = 2.776565 if givefrom == 8 & male == 0

replace se_expect1 = 2.68152 if givefrom == 9 & male == 1
replace se_expect2 = 2.221132 if givefrom == 9 & male == 0

replace se_expect1 = 2.503299 if givefrom == 10 & male == 1
replace se_expect2 = 2.461412 if givefrom == 10 & male == 0

replace se_expect1 = 2.775569 if givefrom == 11 & male == 1
replace se_expect2 = 2.463207 if givefrom == 11 & male == 0

replace se_expect1 = 3.079133 if givefrom == 12 & male == 1
replace se_expect2 = 2.420097 if givefrom == 12 & male == 0

gen sdexpect1 = se_expect1 * sqrt(number1)
gen sdexpect2 = se_expect2 * sqrt(number2)

gen meanexpect1 = 0
gen meanexpect2 = 0

replace meanexpect1 = 47.15774 if givefrom == 1 & male == 1
replace meanexpect2 = 42.59864 if givefrom == 1 & male == 0

replace meanexpect1 = 37.60417 if givefrom == 2 & male == 1
replace meanexpect2 = 27.58242 if givefrom == 2 & male == 0

replace meanexpect1 = 41.6 if givefrom == 3 & male == 1
replace meanexpect2 = 41.74312 if givefrom == 3 & male == 0

replace meanexpect1 = 51.67894 if givefrom == 4 & male == 1
replace meanexpect2 = 44.51701 if givefrom == 4 & male == 0

replace meanexpect1 = 44.91379 if givefrom == 5 & male == 1
replace meanexpect2 = 39.94228 if givefrom == 5 & male == 0

replace meanexpect1 = 43.54934 if givefrom == 6 & male == 1
replace meanexpect2 = 41.13731 if givefrom == 6 & male == 0

replace meanexpect1 = 47.9889 if givefrom == 7 & male == 1
replace meanexpect2 = 45.96465 if givefrom == 7 & male == 0

replace meanexpect1 = 41.31274 if givefrom == 8 & male == 1
replace meanexpect2 = 38.29856 if givefrom == 8 & male == 0

replace meanexpect1 = 42.7551 if givefrom == 9 & male == 1
replace meanexpect2 = 36.21359 if givefrom == 9 & male == 0

replace meanexpect1 = 43.73093 if givefrom == 10 & male == 1
replace meanexpect2 = 37.68778 if givefrom == 10 & male == 0

replace meanexpect1 = 42.14286 if givefrom == 11 & male == 1
replace meanexpect2 = 34.31429 if givefrom == 11 & male == 0

replace meanexpect1 = 46.15276 if givefrom == 12 & male == 1
replace meanexpect2 = 37.91429 if givefrom == 12 & male == 0

keep participant givefrom male meantransfer1 meantransfer2 meanexpect1 meanexpect2 number1 number2 sdtransfer1 sdtransfer2 sdexpect1 sdexpect2

by givefrom: egen meantransfer11 = max(meantransfer1)
by givefrom: egen meantransfer22 = max(meantransfer2)
by givefrom: egen sdtransfer11 = max(sdtransfer1)
by givefrom: egen sdtransfer22 = max(sdtransfer2)

by givefrom: egen meanexpect11 = max(meanexpect1)
by givefrom: egen meanexpect22 = max(meanexpect2)
by givefrom: egen sdexpect11 = max(sdexpect1)
by givefrom: egen sdexpect22 = max(sdexpect2)

drop meantransfer1 meantransfer2 sdtransfer1 sdtransfer2 meanexpect1 meanexpect2 sdexpect1 sdexpect2
rename meantransfer11 meantransfer1 
rename meantransfer22 meantransfer2
rename sdtransfer11 sdtransfer1
rename sdtransfer22 sdtransfer2

rename meanexpect11 meanexpect1 
rename meanexpect22 meanexpect2
rename sdexpect11 sdexpect1
rename sdexpect22 sdexpect2

bysort givefrom: gen number = _n
drop if number!=1

gen observation1 = number1*7
gen observation2 = number2*7

rename observation1 tsample 
rename observation2 csample

rename meantransfer1 tmean 
rename meantransfer2 cmean

rename sdtransfer1 tsd 
rename sdtransfer2 csd

*********** heterogeneity

metan tsample tmean tsd csample cmean csd, sortby(givefrom) 
drop tmean tsd cmean csd

rename meanexpect1 tmean 
rename meanexpect2 cmean

rename sdexpect1 tsd 
rename sdexpect2 csd

metan tsample tmean tsd csample cmean csd, sortby(givefrom) 

*********************************************** correlation between gender inequality and sex differences 

gen cohensTrans = 0
replace cohensTrans = .18021 if givefrom == 1
replace cohensTrans = .426588 if givefrom == 2
replace cohensTrans = .023933 if givefrom == 3
replace cohensTrans = .234171 if givefrom == 4
replace cohensTrans = .261688 if givefrom == 5
replace cohensTrans = .078569 if givefrom == 6
replace cohensTrans = .056568 if givefrom == 7
replace cohensTrans = -.042878 if givefrom == 8
replace cohensTrans = .244908 if givefrom == 9
replace cohensTrans = .21124 if givefrom == 10
replace cohensTrans = .17609 if givefrom == 11
replace cohensTrans = .236821 if givefrom == 12

gen cohensExpect = 0
replace cohensExpect = .188122 if givefrom == 1
replace cohensExpect = .434732 if givefrom == 2
replace cohensExpect = -.006028 if givefrom == 3
replace cohensExpect = .305573 if givefrom == 4
replace cohensExpect = .205025 if givefrom == 5
replace cohensExpect = .09486 if givefrom == 6
replace cohensExpect = .073342 if givefrom == 7
replace cohensExpect = .107218 if givefrom == 8
replace cohensExpect = .266179 if givefrom == 9
replace cohensExpect = .243203 if givefrom == 10
replace cohensExpect = .29834 if givefrom == 11
replace cohensExpect = .296401 if givefrom == 12

*** gender inequality index 2014 (no value for England available, used United Kingdom instead)
********1 "Mexico" 2 "Japan" 3 "Germany" 4 "Israel" 5 "India" 6 "Usa" 7 "Venezuela" 8 "Russia" 9 "Chile" 10 "Austria" 11 "Australia" 12 "England"******************

gen inequality = 0
replace inequality = 0.373 if givefrom==1
replace inequality = 0.133 if givefrom==2
replace inequality = 0.041 if givefrom==3
replace inequality = 0.101 if givefrom==4
replace inequality = 0.563 if givefrom==5
replace inequality = 0.280 if givefrom==6
replace inequality = 0.476 if givefrom==7
replace inequality = 0.276 if givefrom==8
replace inequality = 0.338 if givefrom==9
replace inequality = 0.053 if givefrom==10
replace inequality = 0.110 if givefrom==11
replace inequality = 0.177 if givefrom==12

**** Figure B3 (Supporting Information)

keep participant givefrom inequality cohensTrans cohensExp 
collapse (mean) inequality cohensTrans cohensExp, by(givefrom)
label define givefrom 1 "Mexico" 2 "Japan" 3 "Germany" 4 "Israel" 5 "India" 6 "Usa" 7 "Venezuela" 8 "Russia" 9 "Chile" 10 "Austria" 11 "Australia" 12 "England" 13 "random"
label value givefrom givefrom
twoway scatter inequality cohensTrans if givefrom !=11, mlabel(givefrom) mcolor(black) mlabcolor(black) mlabsize (small) xtitle(Cohens d for sex difference in transfer) ///
ytitle(Gender Inequality) graphregion(color(white)) xlabel(-0.1(0.1)0.6) leg(off)|| scatter inequality cohensTrans if givefrom ==11, mlabel(givefrom) mcolor(black) mlabcolor(black) mlabsize (small) mlabpos(2) xtitle(Cohens d for sex difference in transfer) ///
ytitle(Gender Inequality) graphregion(color(white)) xlabel(-0.1(0.1)0.6) leg(off)
graph save trans, replace
twoway scatter inequality cohensExpect if givefrom !=6 & givefrom !=11, mlabel(givefrom) mcolor(black) mlabcolor(black) mlabsize (small) xtitle(Cohens d for sex difference in expectation) ///
ytitle(Gender Inequality) graphregion(color(white)) xlabel(-0.1(0.1)0.6) leg(off)|| scatter inequality cohensExpect if givefrom ==6| givefrom ==11, mlabel(givefrom) mcolor(black) mlabcolor(black) mlabsize (small) mlabpos(2) xtitle(Cohens d for sex difference in expectation) ///
ytitle("") graphregion(color(white)) xlabel(-0.1(0.1)0.6) leg(off)
graph save expect, replace
graph combine trans.gph expect.gph, graphregion(color(white)) saving(FigureS3.tif, replace)
spearman inequality cohensTrans
spearman inequality cohensExp

********without USA*********

drop if givefrom == 6
spearman inequality cohensTrans
spearman inequality cohensExp

restore

******** generating dummies for sobel mediation 

gen givefrom2=0
replace givefrom2=1 if givefrom==2
gen givefrom3=0
replace givefrom3=1 if givefrom==3
gen givefrom4=0
replace givefrom4=1 if givefrom==4
gen givefrom5=0
replace givefrom5=1 if givefrom==5
gen givefrom6=0
replace givefrom6=1 if givefrom==6
gen givefrom7=0
replace givefrom7=1 if givefrom==7
gen givefrom8=0
replace givefrom8=1 if givefrom==8
gen givefrom9=0
replace givefrom9=1 if givefrom==9
gen givefrom10=0
replace givefrom10=1 if givefrom==10
gen givefrom11=0
replace givefrom11=1 if givefrom==11
gen givefrom12=0
replace givefrom12=1 if givefrom==12

replace givefrom2=-1 if givefrom==1
replace givefrom3=-1 if givefrom==1
replace givefrom4=-1 if givefrom==1
replace givefrom5=-1 if givefrom==1
replace givefrom6=-1 if givefrom==1
replace givefrom7=-1 if givefrom==1
replace givefrom8=-1 if givefrom==1
replace givefrom9=-1 if givefrom==1
replace givefrom10=-1 if givefrom==1
replace givefrom11=-1 if givefrom==1
replace givefrom12=-1 if givefrom==1

gen giveto2 = 0
replace giveto2 = 1 if giveto==2
replace giveto2 = -1 if giveto==1

gen giveto3 = 0
replace giveto3 = 1 if giveto==3
replace giveto3 = -1 if giveto==1

gen giveto4 = 0
replace giveto4 = 1 if giveto==4
replace giveto4 = -1 if giveto==1

gen giveto5 = 0
replace giveto5 = 1 if giveto==5
replace giveto5 = -1 if giveto==1

gen giveto6 = 0
replace giveto6 = 1 if giveto==6
replace giveto6 = -1 if giveto==1

gen giveto7 = 0
replace giveto7 = 1 if giveto==7
replace giveto7 = -1 if giveto==1

gen giveto8 = 0
replace giveto8 = 1 if giveto==8
replace giveto8 = -1 if giveto==1

gen giveto9 = 0
replace giveto9 = 1 if giveto==9
replace giveto9 = -1 if giveto==1

gen giveto10 = 0
replace giveto10 = 1 if giveto==10
replace giveto10 = -1 if giveto==1

gen giveto11 = 0
replace giveto11 = 1 if giveto==11
replace giveto11 = -1 if giveto==1

gen giveto12 = 0
replace giveto12 = 1 if giveto==12
replace giveto12 = -1 if giveto==1

gen giveto13 = 0
replace giveto13 = 1 if giveto == 13
replace giveto13 = -1 if giveto == 1

center givefrom2 
center givefrom3
center givefrom4
center givefrom5
center givefrom6
center givefrom7
center givefrom8
center givefrom9
center givefrom10
center givefrom11
center givefrom12

center giveto2
center giveto3
center giveto4
center giveto5
center giveto6
center giveto7
center giveto8
center giveto9
center giveto10
center giveto11
center giveto12
center giveto13

rename c_givefrom2 fMex
rename c_givefrom3 fJap
rename c_givefrom4 fIsr
rename c_givefrom5 fInd
rename c_givefrom6 fUSA
rename c_givefrom7 fVene
rename c_givefrom8 fRuss
rename c_givefrom9 fChile
rename c_givefrom10 fAustria
rename c_givefrom11 fAustralia
rename c_givefrom12 fEng

rename c_giveto2 tMex
rename c_giveto3 tJap
rename c_giveto4 tIsr
rename c_giveto5 tInd
rename c_giveto6 tUSA
rename c_giveto7 tVene
rename c_giveto8 tRuss
rename c_giveto9 tChile
rename c_giveto10 tAustria
rename c_giveto11 tAustralia
rename c_giveto12 tEng
rename c_giveto13 tRand


***check

xi3: reg transfer c_male c_age fMex fJap fIsr fInd fUSA fVene fRuss fChile fAustria fAustralia fEng tMex tJap tIsr tInd tUSA tVene tRuss tChile tAustria tAustralia tEng tRand, cluster(participant)

**** sobel mediation analysis

sgmediation transfer, mv(c_expectation) iv(c_male) cv(c_age fMex fJap fIsr fInd fUSA fVene fRuss fChile fAustria fAustralia fEng) 

xi3: reg transfer c_male c_age fMex fJap fIsr fInd fUSA fVene fRuss fChile fAustria fAustralia fEng tMex tJap tIsr tInd tUSA tVene tRuss tChile tAustria tAustralia tEng tRand, cluster(participant)
bootstrap r(dir_eff) r(ind_eff), cluster(participant) reps(5000): sgmediation transfer, mv(c_expectation) iv(c_male) cv(c_age fMex fJap fIsr fInd fUSA fVene fRuss fChile fAustria fAustralia fEng) 
estat bootstrap, percentile bc 


***************************************************************results reported in the Supporting Information

**** tobit regressions for main analyses (Table B1)

eststo clear
xi3: tobit transfer c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRand, cluster(participant) ll(0) ul (100)
eststo
xi3: tobit transfer c_expectation c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRand, cluster(participant) ll(0) ul(100)
eststo
xi3: tobit transfer c_age c_male*c_ingroup fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng, cluster(participant) ll(0) ul(100)
eststo
xi3: tobit expectation c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRand, cluster(participant) ll(0) ul(100)
eststo
xi3: tobit net_transfer c_male c_age fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng toMex toJap toIsr toInd toUSA toVene toRuss toChile toAustria toAustralia toEng toRand, cluster(participant) ll(-100) ul (100)
eststo
esttab using gender_Tobit.rtf , replace label compress ar2


*** further factors predicting transfers and net-transfers and their interaction with sex

****prepare
***spatial distance (calculated with the help of http://www.entfernungsrechner.net/en) - used United Kingdom instead of England

****1 "Mexico" 2 "Japan" 3 "Germany" 4 "Israel" 5 "India" 6 "Usa" 7 "Venezuela" 8 "Russia" 9 "Chile" 10 "Austria" 11 "Australia" 12 "England"******************

gen distance=0 if giveto==givefrom

replace distance= 5550 if givefrom==8 & giveto==10
replace distance= 12427 if givefrom==8 & giveto==7
replace distance= 17132 if givefrom==8 & giveto==9
replace distance= 5614 if givefrom==8 & giveto==12
replace distance= 9984 if givefrom==8 & giveto==11

replace distance= 5550 if givefrom==10 & giveto==8
replace distance= 8816 if givefrom==10 & giveto==7
replace distance= 12579 if givefrom==10 & giveto==9
replace distance= 1515 if givefrom==10 & giveto==12
replace distance= 14212 if givefrom==10 & giveto==11

replace distance= 12427 if givefrom==7 & giveto==8
replace distance= 8816 if givefrom==7 & giveto==10
replace distance= 4710 if givefrom==7 & giveto==9
replace distance= 7750 if givefrom==7 & giveto==12
replace distance= 17002 if givefrom==7 & giveto==11

replace distance= 17132 if givefrom==9 & giveto==8
replace distance= 12579 if givefrom==9 & giveto==10
replace distance= 4710 if givefrom==9 & giveto==7
replace distance= 12001 if givefrom==9 & giveto==12
replace distance= 12734 if givefrom==9 & giveto==11

replace distance= 5614 if givefrom==12 & giveto==8
replace distance= 1515 if givefrom==12 & giveto==10
replace distance= 7750 if givefrom==12 & giveto==7
replace distance= 12001 if givefrom==12 & giveto==9
replace distance= 15206 if givefrom==12 & giveto==11

replace distance= 17002 if givefrom==11 & giveto==7
replace distance= 99834 if givefrom==11 & giveto==8
replace distance= 12734 if givefrom==11 & giveto==9
replace distance= 14212 if givefrom==11 & giveto==10
replace distance= 15206 if givefrom==11 & giveto==12

replace distance= 13577 if givefrom==6 & giveto==5
replace distance= 7861 if givefrom==6 & giveto==3
replace distance= 1633 if givefrom==6 & giveto==1
replace distance= 10860 if givefrom==6 & giveto==4
replace distance= 10150 if givefrom==6 & giveto==2

replace distance= 6752 if givefrom==5 & giveto==3
replace distance= 15094 if givefrom==5 & giveto==1
replace distance= 4534 if givefrom==5 & giveto==4
replace distance= 5959 if givefrom==5 & giveto==2
replace distance= 13577 if givefrom==5 & giveto==6

replace distance= 9448 if givefrom==3 & giveto==1
replace distance= 3002 if givefrom==3 & giveto==4
replace distance= 9048 if givefrom==3 & giveto==2
replace distance= 7861 if givefrom==3 & giveto==6
replace distance= 6752 if givefrom==3 & giveto==5

replace distance= 12429 if givefrom==1 & giveto==4
replace distance= 10798 if givefrom==1 & giveto==2
replace distance= 1633 if givefrom==1 & giveto==6
replace distance= 15094 if givefrom==1 & giveto==5
replace distance= 9448 if givefrom==1 & giveto==3

replace distance= 9084 if givefrom==4 & giveto==2
replace distance= 10860 if givefrom==4 & giveto==6
replace distance= 4534 if givefrom==4 & giveto==5
replace distance= 3002 if givefrom==4 & giveto==3
replace distance= 12429 if givefrom==4 & giveto==1

replace distance= 10150 if givefrom==2 & giveto==6
replace distance= 5959 if givefrom==2 & giveto==5
replace distance= 9048 if givefrom==2 & giveto==3
replace distance= 10798 if givefrom==2 & giveto==1
replace distance= 9084 if givefrom==2 & giveto==4

***income inequality 

gen GDPfrom = 0
replace GDPfrom = 16721 if givefrom == 1
replace GDPfrom = 36787 if givefrom == 2
replace GDPfrom = 44946 if givefrom == 3
replace GDPfrom = 32404 if givefrom == 4
replace GDPfrom = 5352  if givefrom == 5
replace GDPfrom = 52615 if givefrom == 6
replace GDPfrom = 16673 if givefrom == 7
replace GDPfrom = 25411 if givefrom == 8
replace GDPfrom = 23460 if givefrom == 9
replace GDPfrom = 47250 if givefrom == 10
replace GDPfrom = 47389 if givefrom == 11
replace GDPfrom = 41159 if givefrom == 12

gen GDPto = 0
replace GDPto = 16721 if giveto == 1
replace GDPto = 36787 if giveto == 2
replace GDPto = 44946 if giveto == 3
replace GDPto = 32404 if giveto == 4
replace GDPto = 5352  if giveto == 5
replace GDPto = 52615 if giveto == 6
replace GDPto = 16673 if giveto == 7
replace GDPto = 25411 if giveto == 8
replace GDPto = 23460 if giveto == 9
replace GDPto = 47250 if giveto == 10
replace GDPto = 47389 if giveto == 11
replace GDPto = 41159 if giveto == 12

gen diff_GDP = GDPfrom - GDPto

*** hofstede values - distance between two nations 
********1 "Mexico" 2 "Japan" 3 "Germany" 4 "Israel" 5 "India" 6 "Usa" 7 "Venezuela" 8 "Russia" 9 "Chile" 10 "Austria" 11 "Australia" 12 "England"******************

gen powerdistanceother = 0
replace powerdistanceother = 35 if giveto==3
replace powerdistanceother = 40 if giveto==6
replace powerdistanceother = 81 if giveto==1
replace powerdistanceother = 54 if giveto==2
replace powerdistanceother = 77 if giveto==5
replace powerdistanceother = 13 if giveto==4
replace powerdistanceother = 93 if giveto==8
replace powerdistanceother = 11 if giveto==10
replace powerdistanceother = 81 if giveto==7
replace powerdistanceother = 63 if giveto==9
replace powerdistanceother = 35 if giveto==12
replace powerdistanceother = 36 if giveto==11

gen diff_powerdist=powerdistance-powerdistanceother

gen individualismother = 0
replace individualismother = 67 if giveto==3
replace individualismother = 91 if giveto==6
replace individualismother = 30 if giveto==1
replace individualismother = 46 if giveto==2
replace individualismother = 48 if giveto==5
replace individualismother = 54 if giveto==4
replace individualismother = 39 if giveto==8
replace individualismother = 55 if giveto==10
replace individualismother = 12 if giveto==7
replace individualismother = 23 if giveto==9
replace individualismother = 89 if giveto==12
replace individualismother = 90 if giveto==11

gen diff_individualism=individualism-individualismother

gen masculinityother = 0
replace masculinityother = 66 if giveto==3
replace masculinityother = 62 if giveto==6
replace masculinityother = 69 if giveto==1
replace masculinityother = 95 if giveto==2
replace masculinityother = 56 if giveto==5
replace masculinityother = 47 if giveto==4
replace masculinityother = 36 if giveto==8
replace masculinityother = 79 if giveto==10
replace masculinityother = 73 if giveto==7
replace masculinityother = 28 if giveto==9
replace masculinityother = 66 if giveto==12
replace masculinityother = 61 if giveto==11

gen diff_masculinity=masculinity-masculinityother

gen uncertaintyother = 0
replace uncertaintyother = 65 if giveto==3
replace uncertaintyother = 46 if giveto==6
replace uncertaintyother = 82 if giveto==1
replace uncertaintyother = 92 if giveto==2
replace uncertaintyother = 40 if giveto==5
replace uncertaintyother = 81 if giveto==4
replace uncertaintyother = 95 if giveto==8
replace uncertaintyother = 70 if giveto==10
replace uncertaintyother = 76 if giveto==7
replace uncertaintyother = 86 if giveto==9
replace uncertaintyother = 35 if giveto==12
replace uncertaintyother = 51 if giveto==11

gen diff_uncertainty=uncertainty-uncertaintyother

gen longtermother = 0
replace longtermother = 83 if giveto==3
replace longtermother = 26 if giveto==6
replace longtermother = 24 if giveto==1
replace longtermother = 88 if giveto==2
replace longtermother = 51 if giveto==5
replace longtermother = 38 if giveto==4
replace longtermother = 81 if giveto==8
replace longtermother = 60 if giveto==10
replace longtermother = 16 if giveto==7
replace longtermother = 31 if giveto==9
replace longtermother = 51 if giveto==12
replace longtermother = 21 if giveto==11

gen diff_longterm=longterm-longtermother

gen diff_hofstede_eukl = (diff_longterm^2+ diff_uncertainty^2 + diff_masculinity^2 + diff_individualism^2 + diff_powerdist^2)^0.5

*** Table B2

center distance
center diff_GDP
center diff_hofst

preserve
drop if giveto==13

eststo clear
xi3: reg transfer c_male*c_ingroup c_male*c_distance c_male*c_diff_GDP c_male*c_diff_hofst fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng c_age, cluster (participant)
eststo
xi3: reg expect c_male*c_ingroup c_male*c_distance c_male*c_diff_GDP c_male*c_diff_hofst fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng c_age, cluster (participant)
eststo
xi3: reg net_transfer c_male*c_ingroup c_male*c_distance c_male*c_diff_GDP c_male*c_diff_hofst fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng c_age, cluster (participant)
eststo
esttab using net_transfers.rtf , replace label star(+ .10 * .05 ** .01 *** .001)compress ar2

*** for men and women separately

xi3: reg net_transfer c_ingroup c_distance c_diff_GDP c_diff_hofst fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng c_age if male==1, cluster (participant)
xi3: reg net_transfer c_ingroup c_distance c_diff_GDP c_diff_hofst fromMex fromJap fromIsr fromInd fromUSA fromVene fromRuss fromChile fromAustria fromAustralia fromEng c_age if male==0, cluster (participant)

restore

****norm values Table C1 
***** etc.
gen study1 = 0
replace study1=1 if givefrom==1
replace study1=1 if givefrom==2
replace study1=1 if givefrom==3
replace study1=1 if givefrom==4
replace study1=1 if givefrom==5
replace study1=1 if givefrom==6

*****1: Mexico; 2: Japan; 3: Germany; 4: Israel; 5: India; 6: Usa; 7: Venezuela; 8: Russia; 9: Chile; 10: Austria; 11: Australia; 12: England; 13: random******************

****************************** cooperation distributions between sexes

egen transfercat = cut(transfer), at(0(10)110)
collapse (count) n = participant, by(transfercat givefrom sex)

bysort givefrom sex: egen sum = sum(n)

gen p = 100/sum*n
replace transfercat = transfercat+3 if sex == 2

{
preserve
keep if givefrom == 1
twoway (bar p transfercat if sex == 1, lcolor(green)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(green) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Mexico) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small) ) ///
ytitle("", margin(medium) size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Mexico, replace)  
restore

preserve
keep if givefrom == 2
twoway (bar p transfercat if sex == 1, lcolor(orange)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(orange) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Japan) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin)labsize(small)) ///
ytitle("", margin(medium) size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Japan, replace)  
restore

preserve
keep if givefrom == 3
twoway (bar p transfercat if sex == 1, lcolor(blue)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(blue) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Germany) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium) size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Germany, replace)  
restore

preserve
keep if givefrom == 4
twoway (bar p transfercat if sex == 1, lcolor(red)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(red) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Israel) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Israel, replace)  
restore

preserve
keep if givefrom == 5
twoway (bar p transfercat if sex == 1, lcolor(black)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(black) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(India) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(India, replace)  
restore

preserve
keep if givefrom == 6
twoway (bar p transfercat if sex == 1, lcolor(yellow)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(yellow) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(USA) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(USA, replace)  
restore

preserve
keep if givefrom == 7
twoway (bar p transfercat if sex == 1, lcolor(erose)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(erose) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Venezuela) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Venezuela, replace)  
restore

preserve
keep if givefrom == 8
twoway (bar p transfercat if sex == 1, lcolor(ebblue)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(ebblue) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Russia) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Russia, replace)  
restore

preserve
keep if givefrom == 9
twoway (bar p transfercat if sex == 1, lcolor(sandb)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(sandb) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) bgcolor(white) ///
title(Chile) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Chile, replace)  
restore

preserve
keep if givefrom == 10
twoway (bar p transfercat if sex == 1, lcolor(magenta)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(magenta) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Austria) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Austria, replace)  
restore

preserve
keep if givefrom == 11
twoway (bar p transfercat if sex == 1, lcolor(gray)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(gray) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Australia) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Australia, replace)  
restore

preserve
keep if givefrom == 12
twoway (bar p transfercat if sex == 1, lcolor(dknavy)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p transfercat if sex == 2, color(dknavy) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white) ) ///
title(England) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(England, replace)  
restore


}
graph combine Mexico Japan Germany Israel India USA Venezuela Russia Chile Austria Australia England, cols(3)  l1("Proportion of participants (in %)", size (small)) b1("transfer", size (small)) xsize(10) ///
 ysize(8) graphregion(margin(zero)) graphr(fc(white)) plotregion(color(white)) 
 
 graph export FigureB1.tif, as(tif) replace
 
 ****************************** expectation distributions between sexes (Figures B1 and B2)
clear
use gender_all

egen expectationcat = cut(expectation), at(0(10)110)
collapse (count) n = participant, by(expectationcat givefrom sex)

bysort givefrom sex: egen sum = sum(n)

gen p = 100/sum*n
replace expectationcat = expectationcat+3 if sex == 2

{
preserve
keep if givefrom == 1
twoway (bar p expectationcat if sex == 1, lcolor(green)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(green) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Mexico) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small) ) ///
ytitle("", margin(medium) size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Mexico2, replace)  
restore

preserve
keep if givefrom == 2
twoway (bar p expectationcat if sex == 1, lcolor(orange)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(orange) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Japan) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin)labsize(small)) ///
ytitle("", margin(medium) size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Japan2, replace)  
restore

preserve
keep if givefrom == 3
twoway (bar p expectationcat if sex == 1, lcolor(blue)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(blue) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Germany) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium) size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Germany2, replace)  
restore

preserve
keep if givefrom == 4
twoway (bar p expectationcat if sex == 1, lcolor(red)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(red) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Israel) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Israel2, replace)  
restore

preserve
keep if givefrom == 5
twoway (bar p expectationcat if sex == 1, lcolor(black)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(black) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(India) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(India2, replace)  
restore

preserve
keep if givefrom == 6
twoway (bar p expectationcat if sex == 1, lcolor(yellow)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(yellow) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(USA) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(USA2, replace)  
restore

preserve
keep if givefrom == 7
twoway (bar p expectationcat if sex == 1, lcolor(erose)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(erose) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Venezuela) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Venezuela2, replace)  
restore

preserve
keep if givefrom == 8
twoway (bar p expectationcat if sex == 1, lcolor(ebblue)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(ebblue) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Russia) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Russia2, replace)  
restore

preserve
keep if givefrom == 9
twoway (bar p expectationcat if sex == 1, lcolor(sandb)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(sandb) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) bgcolor(white) ///
title(Chile) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Chile2, replace)  
restore

preserve
keep if givefrom == 10
twoway (bar p expectationcat if sex == 1, lcolor(magenta)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(magenta) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Austria) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Austria2, replace)  
restore

preserve
keep if givefrom == 11
twoway (bar p expectationcat if sex == 1, lcolor(gray)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(gray) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white)) ///
title(Australia) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Australia2, replace)  
restore

preserve
keep if givefrom == 12
twoway (bar p expectationcat if sex == 1, lcolor(dknavy)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p expectationcat if sex == 2, color(dknavy) barwidth(4)), ///
graphr(fc(white)lcolor(white)) plotregion(color(white) ) ///
title(England) ///
xtitle("", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(small)) ///
ytitle("", margin(medium)size(small)) ///
ylab(0(10)30, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(England2, replace)  
restore


}
graph combine Mexico2 Japan2 Germany2 Israel2 India2 USA2 Venezuela2 Russia2 Chile2 Austria2 Australia2 England2, cols(3)  l1("Proportion of participants (in %)", size (small)) b1("expectation", size (small)) xsize(10) ///
 ysize(8) graphregion(margin(zero)) graphr(fc(white)) plotregion(color(white)) 

graph export FigureB2.tif, as(tif) replace

************** transfer, expectation, net-transfer from and to different countries separated by gender
bysort givefrom giveto male: summarize transfer
bysort givefrom giveto male: summarize expect
bysort givefrom giveto male: summarize net_transfer

*************** overall transfers, expectations and net-transfers from different countries (last column)
bysort givefrom male: summarize transfer
bysort givefrom male: summarize expect
bysort givefrom male: summarize net_transfer

************* transfers, expectations and net-transfers by Study and country (study 1 = 1 --> subsample 2)
bysort giveto male: summarize transfer if study1 == 1
bysort giveto male: summarize transfer if study1 == 0
bysort giveto male: summarize expect if study1 == 1
bysort giveto male: summarize expect if study1 == 0
bysort giveto male: summarize net_transfer if study1 == 1
bysort giveto male: summarize net_transfer if study1 == 0

************ effect sizes for transfers, expectations, and net-transfers from and to different countries

bysort givefrom giveto: esize twosample transfer, by(male) cohensd
bysort givefrom giveto: esize twosample expect, by(male) cohensd
bysort givefrom giveto: esize twosample net_transfer, by(male) cohensd

************ effect sizes for transfers, expectations, and net-transfers from different countries
bysort givefrom: esize twosample transfer, by(male) cohensd
bysort givefrom: esize twosample expect, by(male) cohensd
bysort givefrom: esize twosample net_transfer, by(male) cohensd

************* effect sizes for transfers, expectations and net-transfers by Study and country (study 1 = 1 --> subsample 2)
esize twosample transfer if study1==1, by(male) cohensd
esize twosample expect if study1==1, by(male) cohensd
esize twosample net_transfer if study1==1, by(male) cohensd
esize twosample transfer if study1==0, by(male) cohensd
esize twosample expect if study1==0, by(male) cohensd
esize twosample net_transfer if study1==0, by(male) cohensd

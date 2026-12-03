// 
//
//
//     Create Data File for the cross cultural study Latin America 
//     Last worked on 21.01.2018
//
//
//


set more off
global merging = "C:\Latin America\Pre-processing Data (STATA)" /* change global directory to the dofile folder here */
global analysis = "C:\Latin America\" /* change global directory to the dofile folder here */


* Merging all individual files
use "$merging\venezuela.dta", clear
append using "$merging\usa.dta"
append using "$merging\peru.dta"
append using "$merging\colombia.dta"
append using "$merging\chile.dta"

drop if live_none == -77
tab country

drop browser - rts4496320 rts4496326- rts4496345 rts4496354 rts4496361- rts4496380 ///
 rts4496390- rts4496409 rts4496418 rts4496424- rts4496443 rts4496453 rts4496460- rnd_pg_4496465 ///
 lfdn- confirm nationality nationality_other spend_most_other rts4491325- rnd_pg_4491478 rts4491325 -rnd_pg_4490949 

// put all distractors with one variable since every different condition would be saved under a different variable

forvalues i = 1/10 {
gen distractor`i' = i1_distract`i'  if i1_distract`i' != -77
replace distractor`i'  = i2_distract`i'  if i2_distract`i'  != -77
replace distractor`i'  = ii1_distract`i'  if ii1_distract`i'  != -77
replace distractor`i'  = ii2_distract`i'  if ii2_distract`i'  != -77
replace distractor`i'  = i_distract`i'  if i_distract`i'  != -77 & country == 5
replace distractor`i'  = ii_distract`i'  if ii_distract`i'  != -77 & country == 5
}
drop  I_OSIO_USA - II_OSIO_Vene order1_con1- II2_OSIO_USA end_svo_a- end_dg_b_4 spend_most p_0001

// gen variable showing if distractor tasks was solved correctly

// gen SVS angle and length

set more off
matrix MSVS = [85,85,85,76,85,68,85,59,85,50,85,41,85,33,85,24,85,15\85,15,87,19,89,24,91,28,93,33,94,37,96,41,98,46,100,50 \50,100,54,98,59,96,63,94,68,93,72,91,76,89,81,87,85,85 \50,100,54,89,59,79,63,68,68,58,72,47,76,36,81,26,85,15\100,50,94,56,88,63,81,69,75,75,69,81,63,88,56,94,50,100 \100,50,98,54,96,59,94,63,93,68,91,72,89,76,87,81,85,85]
 
gen SVSself = 0
gen SVSother = 0
forvalues x = 1/6 { 
   replace SVSself = SVSself + MSVS[`x' , (1 + (svo_`x'-1)*2)]
   replace SVSother =SVSother +  MSVS[`x' , (2 + (svo_`x'-1)*2)]
}
replace SVSself = SVSself / 6 
replace SVSother = SVSother / 6
gen SVSangle =  (atan((SVSother-50) / (SVSself-50))) *360 / (2*_pi) 
sum SVSangle , detail
hist SVSangle, percent

// create the distribution of SVSangle for each country
twoway (kdensity SVSangle if country == 1, lcolor(green) lwidth(medium) lpattern(solid)) ///
(kdensity SVSangle if country == 2, lcolor(orange) lwidth(medium)lpattern(solid)) ///
(kdensity SVSangle if country == 3, lcolor(blue) lwidth(medium)lpattern(solid)) ///
(kdensity SVSangle if country == 4, lcolor(red) lwidth(medium)lpattern(solid)) ///
(kdensity SVSangle if country == 5, lcolor(black) lwidth(medium)lpattern(solid)), ///
title(Distribution of SVO) ///
xtitle("SVOangle", margin(medium))  ///
ytitle("Proportion people (in %)", margin(medium)) ///
legend (row(1) order(1 "Chile" 2 "Peru" 3 "Colombia" 4 "Venezuela" 5 "USA")) xsize(4) ysize (4) name(pvalues, replace) scheme(turkismagenta) 

ksmirnov SVSangle if country == 3 | country == 4, by(country) // test whether the distribution of SVO in countries is significantly different from each other , Differences: Peru vs USA, colombia, venezuela & colombia vs. USA

// create the distribution of SVSangle for each country
twoway (kdensity age if country == 1, lcolor(green) lwidth(medium) lpattern(solid)) ///
(kdensity age if country == 2, lcolor(orange) lwidth(medium)lpattern(solid)) ///
(kdensity age if country == 3, lcolor(blue) lwidth(medium)lpattern(solid)) ///
(kdensity age if country == 4, lcolor(red) lwidth(medium)lpattern(solid)) ///
(kdensity age if country == 5, lcolor(black) lwidth(medium)lpattern(solid)), ///
title(Age Distribution) ///
xtitle("Age", margin(medium))  ///
ytitle("Proportion people (in %)", margin(medium)) ///
legend (row(1) order(1 "Chile" 2 "Peru" 3 "Colombia" 4 "Venezuela" 5 "USA")) xsize(4) ysize (4) name(pvalues, replace) scheme(turkismagenta) 

save "$merging\all.dta", replace


// overall reshape of the data
use "$merging\all.dta", clear

gen ownDG = DGstage1
gen ownOSIO = OSIOstage1

gen rt_ownDG = rt_DGstage1
gen rt_ownOSIO = rt_OSIOstage1

sort country 
gen subject = _n
reshape long rt_DGstage rt_OSIOstage DGstage OSIOstage stage, i(subject) j(periode)

rename stage receiverCountry
rename DGstage DG
rename OSIOstage OSIO
rename rt_DGstage rt_DG
rename rt_OSIOstage rt_OSIO

gen family = 0
replace family = 1 if receiverCountry == 1 & family == 1
replace family = 1 if receiverCountry == 2 & family_peru == 1
replace family = 1 if receiverCountry == 3 & family_colom == 1
replace family = 1 if receiverCountry == 4 & family_vene == 1
replace family = 1 if receiverCountry == 5 & family_usa == 1

gen travel = 0
replace travel = 1 if receiverCountry == 1 & travel_chile == 1
replace travel = 1 if receiverCountry == 2 & travel_peru == 1
replace travel = 1 if receiverCountry == 3 & travel_colom == 1
replace travel = 1 if receiverCountry == 4 & travel_vene == 1
replace travel = 1 if receiverCountry == 5 & travel_usa == 1

gen employ = 0
replace employ = 1 if receiverCountry == 1 & employ_chile == 1
replace employ = 1 if receiverCountry == 2 & employ_peru == 1
replace employ = 1 if receiverCountry == 3 & employ_colom == 1
replace employ = 1 if receiverCountry == 4 & employ_vene == 1
replace employ = 1 if receiverCountry == 5 & employ_usa == 1

gen live = 0
replace live = 1 if receiverCountry == 1 & live_chile == 1
replace live = 1 if receiverCountry == 2 & live_peru == 1
replace live = 1 if receiverCountry == 3 & live_colom == 1
replace live = 1 if receiverCountry == 4 & live_vene == 1
replace live = 1 if receiverCountry == 5 & live_usa == 1

gen contact = 0
replace contact = 1 if live == 1 | employ == 1 | travel == 1 | family == 1


order country subject SVSangle gender age bed USA periode receiverCountry DG OSI rt_DG rt_OSI education income svo_1- svo_6 


sort country subj period
bysort country subject: gen lag_rt_OSIO = rt_OSIO[_n-1]
replace rt_OSIO = rt_OSIO - lag_rt_OSIO
gen rt_OSIO1 = rt_OSIO - lag_rt_OSIO

sort country subj periode
bysort country subject: gen lag_rt_DG = rt_DG[_n-1]
replace rt_DG = rt_DG - lag_rt_DG

order subj periode rt_OSIO lag_rt_OSIO

drop lag_rt_DG lag_rt_OSIO
drop if periode == 0


/* bei diesen hier geht es sich nicht auf -- da ist der vorgänger immer größer als der danach -- wa hier heißt in periode 4 wurde eine rt von 0 reorded
lfdn	country	periode
570		1		4
345		2		4
50		2		3
*/

save "$merging\all_long.dta", replace


// gen variable that sets always the decisions where we met our own country at 0

gen OwnCountry = receiverCountry
replace OwnCountry = 0 if country == receiverCountry

// gen predictors that always set the country that you want to compare agfainst at 0 
gen ChileCountry = receiverCountry
replace ChileCountry = 0 if receiverCountry == 1

gen PeruCountry = receiverCountry
replace PeruCountry = 0 if receiverCountry == 2

gen ColombiaCountry = receiverCountry
replace ColombiaCountry = 0 if receiverCountry == 3

gen VenezuelaCountry = receiverCountry
replace VenezuelaCountry = 0 if receiverCountry == 4

gen USACountry = receiverCountry
replace USACountry = 0 if receiverCountry == 5

// gen predictor for 
gen ChileCountryOwn = country
replace ChileCountryOwn = 0 if country == 1

gen PeruCountryOwn = country
replace PeruCountryOwn = 0 if country == 2

gen ColombiaCountryOwn = country
replace ColombiaCountryOwn = 0 if country == 3

gen VenezuelaCountryOwn = country
replace VenezuelaCountryOwn = 0 if country == 4

gen USACountryOwn = country
replace USACountryOwn = 0 if country == 5

gen ingroup = 0
replace ingroup = 1 if country == receiverCountry


bysort country subject: gen hOSIOingroup = OSIO if ingroup == 1
bysort country subject: egen OSIOingroup = mean(hOSIOingroup)
drop hOSIOingroup

mvdecode OSIO , mv(-77)
gen OSIOdiff = OSIOingroup-OSIO
gen female = 0 if gender == 1
replace female = 1 if gender == 2
save "$merging\all_long1.dta", replace

// ---------------------------------------------------------------------------------------------------

/* 
import excel "$merging\6 dimensions for website 2015 08 16.xls", sheet("6 dimensions for website") firstrow clear
keep if country == "Chile" | country == "Colombia" | country == "Peru" | country == "Venezuela" | country == "U.S.A."
generate var9 = 1 in 1
replace var9 = 2 in 3
replace var9 = 3 in 2
replace var9 = 5 in 4
replace var9 = 4 in 5

rename var9 nationality
reshape wide pdi idv mas uai ltowvs ivr, i(ctr) j(nationality)

replace pdi1 = sum(pdi1)
replace pdi2 = sum(pdi2)
replace pdi3 = sum(pdi3)
replace pdi4 = sum(pdi4)
replace pdi5 = sum(pdi5)

replace idv1 = sum(idv1)
replace idv2 = sum(idv2)
replace idv3 = sum(idv3)
replace idv4 = sum(idv4)
replace idv5 = sum(idv5)

replace mas1 = sum(mas1)
replace mas2 = sum(mas2)
replace mas3 = sum(mas3)
replace mas4 = sum(mas4)
replace mas5 = sum(mas5)

replace uai1 = sum(uai1)
replace uai2 = sum(uai2)
replace uai3 = sum(uai3)
replace uai4 = sum(uai4)
replace uai5 = sum(uai5)

replace ltowvs1 = sum(ltowvs1)
replace ltowvs2 = sum(ltowvs2)
replace ltowvs3 = sum(ltowvs3)
replace ltowvs4 = sum(ltowvs4)
replace ltowvs5 = sum(ltowvs5)

replace ivr1 = sum(ivr1)
replace ivr2 = sum(ivr2)
replace ivr3 = sum(ivr3)
replace ivr4 = sum(ivr4)
replace ivr5 = sum(ivr5)

gen variance_pdi = ((pdi1-((pdi1+pdi2+pdi3+pdi4+pdi5)/5))^2 + ((pdi2-(pdi1+pdi2+pdi3+pdi4+pdi5)/5))^2 + ((pdi3-(pdi1+pdi2+pdi3+pdi4+pdi5)/5))^2 + ((pdi4-(pdi1+pdi2+pdi3+pdi4+pdi5)/5))^2 + ((pdi5-(pdi1+pdi2+pdi3+pdi4+pdi5)/5))^2) /5
gen variance_idv = ((idv1-((idv1+idv2+idv3+idv4+idv5)/5))^2 + ((idv2-(idv1+idv2+idv3+idv4+idv5)/5))^2 + ((idv3-(idv1+idv2+idv3+idv4+idv5)/5))^2 + ((idv4-(idv1+idv2+idv3+idv4+idv5)/5))^2 + ((idv5-(idv1+idv2+idv3+idv4+idv5)/5))^2) /5
gen variance_mas = ((mas1-((mas1+mas2+mas3+mas4+mas5)/5))^2 + ((mas2-(mas1+mas2+mas3+mas4+mas5)/5))^2 + ((mas3-(mas1+mas2+mas3+mas4+mas5)/5))^2 + ((mas4-(mas1+mas2+mas3+mas4+mas5)/5))^2 + ((mas5-(mas1+mas2+mas3+mas4+mas5)/5))^2) /5
gen variance_uai = ((uai1-((uai1+uai2+uai3+uai4+uai5)/5))^2 + ((uai2-(uai1+uai2+uai3+uai4+uai5)/5))^2 + ((uai3-(uai1+uai2+uai3+uai4+uai5)/5))^2 + ((uai4-(uai1+uai2+uai3+uai4+uai5)/5))^2 + ((uai5-(uai1+uai2+uai3+uai4+uai5)/5))^2) /5
gen variance_ltowvs = ((ltowvs1-((ltowvs1+ltowvs2+ltowvs3+ltowvs4+ltowvs5)/5))^2 + ((ltowvs2-(ltowvs1+ltowvs2+ltowvs3+ltowvs4+ltowvs5)/5))^2 + ((ltowvs3-(ltowvs1+ltowvs2+ltowvs3+ltowvs4+ltowvs5)/5))^2 + ((ltowvs4-(ltowvs1+ltowvs2+ltowvs3+ltowvs4+ltowvs5)/5))^2 + ((ltowvs5-(ltowvs1+ltowvs2+ltowvs3+ltowvs4+ltowvs5)/5))^2) /5
gen variance_ivr = ((ivr1-((ivr1+ivr2+ivr3+ivr4+ivr5)/5))^2 + ((ivr2-(ivr1+ivr2+ivr3+ivr4+ivr5)/5))^2 + ((ivr3-(ivr1+ivr2+ivr3+ivr4+ivr5)/5))^2 + ((ivr4-(ivr1+ivr2+ivr3+ivr4+ivr5)/5))^2 + ((ivr5-(ivr1+ivr2+ivr3+ivr4+ivr5)/5))^2) /5

drop country ctr
keep if pdi4 != 0

forvalues x = 1/5 {
forvalues y = 1/5 {
gen normHofstede`x'`y' = ((((pdi`x'-pdi`y')^2/variance_pdi)  + ((idv`x'-idv`y')^2/variance_idv) + ((mas`x'-mas`y')^2/variance_mas) + ((uai`x'-uai`y')^2/variance_uai) + ((ltowvs`x'-ltowvs`y')^2/variance_ltowvs) + ((ivr`x'-ivr`y')^2)/variance_ivr))^0.5
}
}
reshape long normHofstede, i(pdi1) j(mix)

tostring mix, gen(mix_string)
gen country=substr(mix_string, 1, 1)
gen receiverCountry=substr(mix_string, 2, 1)
destring country receiverCountry, replace dpcomma


keep country receiverCountry normHofstede 


save "$merging\Hostede.dta", replace
*/
use "$merging\Hofstede.dta", clear

merge 1:m country receiverCountry using "$merging\all_long1.dta"



order country  subject gender female age education income DGfirst USA periode mix ingroup receiverCountry OwnCountry DG rt_DG ownDG OSIO rt_OSIO ownOSIO OSIOdiff SVSangle SVSself SVSother svo_1 svo_2 svo_3 svo_4 svo_5 svo_6 family travel employ live contact
drop  USACountryOwn VenezuelaCountryOwn ColombiaCountryOwn PeruCountryOwn ChileCountryOwn USACountry VenezuelaCountry ColombiaCountry PeruCountry ChileCountry OSIOingroup

drop family_colom family_peru family_chile family_usa family_none family_vene travel_colom travel_peru travel_chile travel_usa travel_none travel_vene employ_colom employ_peru employ_chile employ_usa employ_none employ_vene live_colom live_peru live_chile live_usa live_none live_vene rt_I1_OSIO_Baseline rt_I1_OSIO_Chile rt_I1_OSIO_Colom rt_I1_OSIO_Peru rt_I1_OSIO_Vene rt_I1_DG_Baseline rt_I1_DG_Chile rt_I1_DG_Colom rt_I1_DG_Peru rt_I1_DG_Vene rt_I2_OSIO_Baseline rt_I2_OSIO_Chile rt_I2_OSIO_Colom rt_I2_OSIO_Peru rt_I2_OSIO_Vene rt_I2_OSIO_USA rt_I2_DG_Baseline rt_I2_DG_Chile rt_I2_DG_Colom rt_I2_DG_Peru rt_I2_DG_Vene rt_I2_DG_USA rt_II1_DG_Baseline rt_II1_DG_Chile rt_II1_DG_Colom rt_II1_DG_Peru rt_II1_DG_Vene rt_II1_OSIO_Baseline rt_II1_OSIO_Chile rt_II1_OSIO_Colom rt_II1_OSIO_Peru rt_II1_OSIO_Vene rt_II2_DG_Baseline rt_II2_DG_Chile rt_II2_DG_Colom rt_II2_DG_Peru rt_II2_DG_Vene rt_II2_DG_USA rt_II2_OSIO_Baseline rt_II2_OSIO_Chile rt_II2_OSIO_Colom rt_II2_OSIO_Peru rt_II2_OSIO_Vene rt_II2_OSIO_USA rt_ownDG rt_ownOSIO rt_OSIO1 _merge order1  

save "$analysis\IngroupFavoritism_LatinAmerica.dta", replace

export excel using "$analysis\IngroupFavoritism_LatinAmerica.xls", firstrow(variables) replace
export delimited using "$analysis\IngroupFavoritism_LatinAmerica.csv", replace

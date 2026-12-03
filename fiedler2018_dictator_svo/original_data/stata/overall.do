clear

global Data_path "C:\Users\Susann Fiedler\Downloads\Latein Amerika Neu\Pre-processing Data (STATA)"          // the directory where all the choice data is stored

use "$Data_path\venezuela.dta"

append using "$Data_path\usa.dta"
append using "$Data_path\peru.dta"
append using "$Data_path\colombia.dta"
append using "$Data_path\chile.dta"

drop if live_none == -77
tab country
order lfdn duration mix gender age education income nationality svo_1 svo_2 svo_3 svo_4 svo_5 svo_6 ///
order1_con1 I1_OSIO_Chile I1_OSIO_Colom I1_OSIO_Peru I1_OSIO_Vene I1_DG_Chile I1_DG_Colom I1_DG_Peru ///
I1_DG_Vene order1_con2 I2_OSIO_Chile I2_OSIO_Colom I2_OSIO_Peru I2_OSIO_Vene I2_OSIO_USA I2_DG_Chile ///
I2_DG_Colom I2_DG_Peru I2_DG_Vene I2_DG_USA order2_con1 II1_DG_Chile II1_DG_Colom II1_DG_Peru ///
II1_DG_Vene II1_OSIO_Chile II1_OSIO_Colom II1_OSIO_Peru II1_OSIO_Vene order2_con2 II2_DG_Chile ///
II2_DG_Colom II2_DG_Peru II2_DG_Vene II2_DG_USA II2_OSIO_Chile II2_OSIO_Colom II2_OSIO_Peru ///
II2_OSIO_Vene II2_OSIO_USA family_colom family_peru family_vene family_usa family_none ///
travel_colom travel_peru travel_vene travel_usa travel_none employ_colom employ_peru employ_vene ///
employ_usa employ_none live_colom live_peru live_vene live_usa live_none rt_I1_OSIO_Chile ///
rt_I1_OSIO_Colom rt_I1_OSIO_Peru rt_I1_OSIO_Vene rt_II1_DG_Chile rt_II1_DG_Colom rt_II1_DG_Peru ///
rt_II1_DG_Vene rt_I2_OSIO_Chile rt_I2_OSIO_Colom rt_I2_OSIO_Peru rt_I2_OSIO_Vene rt_I2_OSIO_USA ///
rt_II2_DG_Chile rt_II2_DG_Colom rt_II2_DG_Peru rt_II2_DG_Vene rt_II2_DG_USA rt_I1_DG_Chile ///
rt_I1_DG_Colom rt_I1_DG_Peru rt_I1_DG_Vene rt_II1_OSIO_Chile rt_II1_OSIO_Colom rt_II1_OSIO_Peru ///
rt_II1_OSIO_Vene rt_I2_DG_Chile rt_I2_DG_Colom rt_I2_DG_Peru rt_I2_DG_Vene rt_I2_DG_USA ///
rt_II2_OSIO_Chile rt_II2_OSIO_Colom rt_II2_OSIO_Peru rt_II2_OSIO_Vene rt_II2_OSIO_USA ///
country bed USA DGfirst stage1 stage2 stage3 stage4 DGstage1 rt_DGstage1 DGstage2 rt_DGstage2 ///
DGstage3 rt_DGstage3 DGstage4 rt_DGstage4 OSIOstage1 rt_OSIOstage1 OSIOstage2 rt_OSIOstage2 ///
OSIOstage3 rt_OSIOstage3 OSIOstage4 rt_OSIOstage4

drop browser - rnd_pg_4496465
drop I1_test1 - I1_test3_filter2_Ecuador
drop I2_test1 I2_test3_Filter2_USA
drop II1_test1 - II1_test3_Filter2_Ecuador
drop II2_test1 - II2_test3_filter2_USA
drop I2_test1_filter1 - I2_test3_Filter2_Ecuador
drop II_test1 - II_test3_filter2_Chile
drop I_test1 - I_test3_filter2_Chile
drop lfdn - duration
drop confirm nationality_other spend_most_other order1_con2 order2_con1 order2_con2 order1 order2 nationality

forvalues i = 1/10 {
gen distractor`i' = i1_distract`i'  if i1_distract`i' != -77
replace distractor`i'  = i2_distract`i'  if i2_distract`i'  != -77
replace distractor`i'  = ii1_distract`i'  if ii1_distract`i'  != -77
replace distractor`i'  = ii2_distract`i'  if ii2_distract`i'  != -77
*replace distractor`i'  = i_distract`i'  if i_distract`i'  != -77 & country == 5
*replace distractor`i'  = ii_distract`i'  if ii_distract`i'  != -77 & country == 5
}
drop  I_OSIO_USA - II_OSIO_Vene
drop order1_con1- II2_OSIO_USA
drop end_svo_a- end_dg_b_4 spend_most p_0001


save "$Data_path\all.dta", replace


* overall reshape of the data
use "$Data_path\all.dta", clear

gen subject = _n
reshape long DGstage OSIOstage stage, i(subject) j(periode)

rename stage receiverCountry
rename DGstage DG
rename OSIOstage OSIO

order country subject gender age bed USA periode receiverCountry DG OSI  education income SVO_1- SVO_6
save "$Data_path\all_clear.dta", replace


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

/// first analysis of H1

xtset subject 
xtreg DG ingroup i.country, re // random effects model
xtreg DG ingroup#i.country, re // random effects model

xtreg DG i.OwnCountry, re // random effects model over all countries
bysort country: xtreg DG i.OwnCountry, re // random effects model for each country indiviudal

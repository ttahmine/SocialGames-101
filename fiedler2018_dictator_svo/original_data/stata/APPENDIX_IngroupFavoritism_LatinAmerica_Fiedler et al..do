// -------------------------------------------------------------------------------------------------
// -------------------------------------------------------------------------------------------------
// Created by Susann Fiedler                                                
// Last changed: 21.01.2017                                                     
// Project: Ingroup Favoritism in Altruistic Behavior:  A Cross-National Study in Latin America
// Investigators: Susann Fiedler, Dshamilja Marie Hellmann, Angela Dorrough, & Andreas Glöckner   
// --------------------------------------------------------------------------------------------------
// --------------------------------------------------------------------------------------------------

set more off
global analysis = "C:\Latin America" /* change global directory to the dofile folder here */


//------------------------------------------------------------------------------------------------------------------------
// Tablle A1: Socio-de,ographic and socio-economic information from each national subsample
//------------------------------------------------------------------------------------------------------------------------
use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
collapse income female age education, by (subject country)
gen realincome = 125 if income == 1
replace realincome = 375 if income == 2
replace realincome = 750 if income == 3
replace realincome = 1250 if income == 4
replace realincome = 1750 if income == 5
replace realincome = 2500 if income == 6
replace realincome = 3500 if income == 7

tabulate education, generate(education)
rename (education1 education2 education3) (primaryschool highschool university)

bysort country: tab female                         
bysort country: sum age                           
bysort country: tab primaryschool
bysort country: tab highschool
bysort country: tab university
bysort country: sum realincome

//------------------------------------------------------------------------------------------------------------------------
// Tablle A2: Score of Hofstede dimensions for all national subsamples (included in the text)
//------------------------------------------------------------------------------------------------------------------------

// ----------------------------------------------------------------------------------------------------------
// Table A3. Uni- and multivariate analyses for the predictors of in-group favoritism (including US-sample)
// ----------------------------------------------------------------------------------------------------------

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear

gen ingroupbias = ownDG - DG

gen realincome = 125 if income == 1
replace realincome = 375 if income == 2
replace realincome = 750 if income == 3
replace realincome = 1250 if income == 4
replace realincome = 1750 if income == 5
replace realincome = 2500 if income == 6
replace realincome = 3500 if income == 7

// centering covariates
center female cfemale
center age  cage
center realincome crealincome
tabulate education, generate(education)
center education2 chighschool
center education3 cuniversity

// centering predictors
center SVSangle cSVSangle
center normHofstede cnormHofstede
center OSIOdiff cOSIOdiff

xtset subject
eststo clear

// Univariate without controls
// ----------------------------
// H3a: Social Distance
xtmixed ingroupbias cOSIOdiff || subject: cOSIOdiff if OwnCountry != 0 
eststo
// H3b: Cultural Distance
xtmixed ingroupbias cnormHofstede || subject: cnormHofstede if OwnCountry != 0  
eststo
// H3d: SVS 
xtmixed ingroupbias cSVSangle || subject: cSVSangle if OwnCountry != 0 
eststo


// Univariate with controls
// ----------------------------  
xtset subject
// H3a: Social Distance
xtmixed ingroupbias cOSIOdiff crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cOSIOdiff if OwnCountry != 0  
eststo
// H3b: Cultural Distance
xtmixed ingroupbias cnormHofstede crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cnormHofstede if OwnCountry != 0  
eststo
// H3d: SVS 
xtmixed ingroupbias cSVSangle crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cSVSangle if OwnCountry != 0 
eststo

// Full model
// ----------------------------  
xtmixed ingroupbias cOSIOdiff cnormHofstede  cSVSangle crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle  if OwnCountry != 0 
eststo

esttab using "Table A3_Univariate&Multivariate_Ingroup(including US).rtf", ar2 label star(+ .10 * .05 ** .01 *** .001) compress replace
// ------------------------------------------------------------------------------------------



// ----------------------------------------------------------------------------------------------------------
// Table A4. Multivariate analyses for the predictors of In-group favoritism and DG giving in in- and out-group 
// interactions both including / excluding subjects from the US with inclusion of control variables
// ----------------------------------------------------------------------------------------------------------

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear

gen ingroupbias = ownDG - DG

gen realincome = 125 if income == 1
replace realincome = 375 if income == 2
replace realincome = 750 if income == 3
replace realincome = 1250 if income == 4
replace realincome = 1750 if income == 5
replace realincome = 2500 if income == 6
replace realincome = 3500 if income == 7

// centering covariates
center female cfemale
center age  cage
center realincome crealincome
tabulate education, generate(education)
center education2 chighschool
center education3 cuniversity

// centering predictors
center SVSangle cSVSangle
center normHofstede cnormHofstede
center OSIOdiff cOSIOdiff
center OSIO cOSIO
center USA cUSA

xtset subject
eststo clear


// In-group favoritism
// ----------------------------  
preserve
drop if country == 5 | receiverCountry == 5  
xi3: reg ingroupbias e.country                                // running just to create the effect coding for the giving country
xtmixed ingroupbias _Icountry_2 _Icountry_3 _Icountry_4 cOSIOdiff cnormHofstede cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome  i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle cUSA if OwnCountry != 0 & country != 5  & receiverCountry != 5
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4                      // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg ingroupbias e.country                                // running just to create the effect coding for the giving country
xtmixed ingroupbias _Icountry_1 _Icountry_3 _Icountry_4 cOSIOdiff cnormHofstede cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome  i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle cUSA if OwnCountry != 0 & country != 5  & receiverCountry != 5
eststo
restore

preserve
xi3: reg ingroupbias e.country                                // running just to create the effect coding for the giving country
xtmixed ingroupbias _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5 cOSIOdiff cnormHofstede cSVSangle  cfemale cage  chighschool cuniversity crealincome  i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle  if OwnCountry != 0 
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5          // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg ingroupbias e.country                                // running just to create the effect coding for the giving country
xtmixed ingroupbias _Icountry_1 _Icountry_3 _Icountry_4 _Icountry_5 cOSIOdiff cnormHofstede cSVSangle  cfemale cage  chighschool cuniversity crealincome  i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle  if OwnCountry != 0 
eststo
restore


// In-group DG
// ----------------------------  
preserve
keep if ingroup == 1
drop if country == 5 | receiverCountry == 5  
xi3: reg DG e.country  
reg DG  _Icountry_2 _Icountry_3 _Icountry_4 cOSIO  cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome if country != 5  & receiverCountry != 5
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4                      // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg DG e.country 
reg DG  _Icountry_1 _Icountry_3 _Icountry_4 cOSIO  cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome  if country != 5  & receiverCountry != 5
eststo
restore

preserve  
keep if ingroup == 1
xi3: reg DG e.country 
reg DG  _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5 cOSIO  cSVSangle  cfemale cage  chighschool cuniversity crealincome  
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5          // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg DG e.country 
reg DG  _Icountry_1 _Icountry_3 _Icountry_4 _Icountry_5 cOSIO  cSVSangle  cfemale cage  chighschool cuniversity crealincome 
eststo
restore


// Out-group DG
// ----------------------------  
preserve
drop if country == 5 | receiverCountry == 5  
xi3: reg DG e.country  
xtmixed DG  _Icountry_2 _Icountry_3 _Icountry_4 cOSIOdiff  cnormHofstede cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome  i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle  cUSA if OwnCountry != 0 & country != 5  & receiverCountry != 5
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4                      // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg DG e.country
xtmixed DG  _Icountry_1 _Icountry_3 _Icountry_4 cOSIOdiff  cnormHofstede cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome  i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle  cUSA if OwnCountry != 0 & country != 5  & receiverCountry != 5
eststo
restore

preserve  
xi3: reg DG e.country 
xtmixed DG _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5 cOSIOdiff  cnormHofstede cSVSangle  cfemale cage  chighschool cuniversity crealincome  i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle  if OwnCountry != 0 
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5          // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg DG e.country 
xtmixed DG _Icountry_1 _Icountry_3 _Icountry_4 _Icountry_5 cOSIOdiff  cnormHofstede cSVSangle  cfemale cage  chighschool cuniversity crealincome  i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle  if OwnCountry != 0 
eststo
restore

esttab using "Table A4_Multivariate_Ingroup&DG.rtf", ar2 label star(+ .10 * .05 ** .01 *** .001) compress replace
// ------------------------------------------------------------------------------------------


// ----------------------------------------------------------------------------------------------------------
// Table A5. Multivariate analyses for the predictors of perceived social distance towards in- and out-group 
// members both including/excluding dictators and receivers from the US with inclusion of sociodemographic 
// controls, nationality of the dictator, nationality of the receiver, and contact
// ----------------------------------------------------------------------------------------------------------

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
replace OSIO = 8 - OSIO
gen realincome = 125 if income == 1
replace realincome = 375 if income == 2
replace realincome = 750 if income == 3
replace realincome = 1250 if income == 4
replace realincome = 1750 if income == 5
replace realincome = 2500 if income == 6
replace realincome = 3500 if income == 7

// centering covariates
center female cfemale
center age  cage
center realincome crealincome
tabulate education, generate(education)
center education2 chighschool
center education3 cuniversity
center contact ccontact

// centering predictors
center SVSangle cSVSangle
center normHofstede cnormHofstede
center USA cUSA

xtset subject
eststo clear

// In-group DG
// ----------------------------  
preserve
keep if ingroup == 1
drop if country == 5 | receiverCountry == 5  
xi3: reg OSIO e.country  
reg OSIO  _Icountry_2 _Icountry_3 _Icountry_4  cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome if country != 5  & receiverCountry != 5
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4                      // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg OSIO e.country 
reg OSIO _Icountry_1 _Icountry_3 _Icountry_4  cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome  if country != 5  & receiverCountry != 5
eststo
restore

preserve  
keep if ingroup == 1
xi3: reg OSIO e.country 
reg OSIO  _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5  cSVSangle  cfemale cage  chighschool cuniversity crealincome  
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5          // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg OSIO e.country 
reg OSIO  _Icountry_1 _Icountry_3 _Icountry_4 _Icountry_5  cSVSangle  cfemale cage  chighschool cuniversity crealincome 
eststo
restore


// Out-group DG
// ----------------------------  
preserve
drop if country == 5 | receiverCountry == 5  
xi3: reg OSIOdiff e.country  
xtmixed OSIOdiff  _Icountry_2 _Icountry_3 _Icountry_4  cnormHofstede cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome ccontact i.receiverCountry || subject:  cnormHofstede  cSVSangle  cUSA if OwnCountry != 0 & country != 5  & receiverCountry != 5
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4                      // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg OSIOdiff e.country
xtmixed OSIOdiff  _Icountry_1 _Icountry_3 _Icountry_4  cnormHofstede cSVSangle cUSA cfemale cage  chighschool cuniversity crealincome ccontact i.receiverCountry || subject:  cnormHofstede  cSVSangle  cUSA if OwnCountry != 0 & country != 5  & receiverCountry != 5
eststo
restore

preserve  
xi3: reg OSIOdiff e.country 
xtmixed OSIOdiff _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5   cnormHofstede cSVSangle  cfemale cage  chighschool cuniversity crealincome ccontact i.receiverCountry || subject:  cnormHofstede  cSVSangle  if OwnCountry != 0 
eststo
drop _Icountry_2 _Icountry_3 _Icountry_4 _Icountry_5          // same analysis like before with different reference group (in stata one group is omitted although the grand mean represents the reference category --> coefficients remain unchanged)
char country [omit] 2
xi3: reg OSIOdiff e.country 
xtmixed OSIOdiff _Icountry_1 _Icountry_3 _Icountry_4 _Icountry_5   cnormHofstede cSVSangle  cfemale cage  chighschool cuniversity crealincome ccontact i.receiverCountry || subject:  cnormHofstede  cSVSangle  if OwnCountry != 0 
eststo
restore

esttab using "Table A5_Multivariate_Ingroup&OSIO.rtf", ar2 label star(+ .10 * .05 ** .01 *** .001) compress replace
// ------------------------------------------------------------------------------------------


// ----------------------------------------------------------------------------------------------------------
// Table A6. Correlation of predictors
// ----------------------------------------------------------------------------------------------------------


pwcorr OSIOdiff normHofstede SVSangle gender age realincome education2 education3, bonferroni sig // repeated measures
pwcorr normHofstede SVSangle gender age realincome education2 education3 if OwnCountry == 0, bonferroni sig // single measures


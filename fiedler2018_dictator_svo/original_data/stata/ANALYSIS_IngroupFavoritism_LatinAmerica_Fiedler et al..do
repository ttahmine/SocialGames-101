// -------------------------------------------------------------------------------------------------
// -------------------------------------------------------------------------------------------------
// Created by Susann Fiedler                                                
// Last changed: 21.01.2017                                                     
// Project: Ingroup Favoritism in Altruistic Behavior:  A Cross-National Study in Latin America
// Investigators: Susann Fiedler, Dshamilja Marie Hellmann,  Angela Dorrough, & Andreas Glöckner   
// --------------------------------------------------------------------------------------------------
// --------------------------------------------------------------------------------------------------

set more off
global analysis = "C:\Latin America" /* change global directory to the dofile folder here */

// ------------------------------------------------------------------------------------------
// (1) Participants and Experimental Design
// -----------------------------------------
use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear

distinct subject                   // N = 915
tab female                         // 49.07 %
sum age                            // Range 18 - 84 , M = 40.47
bysort country: distinct subject   // The set of nations included four Latin American countries, namely Chile (N = 201), Peru (N = 202), Colombia (N = 207), and Venezuela (N = 206), as well as the USA (N = 99). 

// ------------------------------------------------------------------------------------------
// (2) Results:
// --------------
// ------------------------------------------------------------------------------------------
// Results in the text: 
// -------------------  We find strong evidence for national in-group favoritism for the overall sample in that subjects 
// gave on average about points more to national in-goups than to national outgroups (RQ1; t(1828) = 10.78,p< .001).
// ------------------------------------------------------------------------------------------

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
collapse DG, by (subject ingroup country)
ttest DG, by(ingroup)


// --------------------------------------------------------------------------------------------------------
// Figure 2 
// --------- Dictator Game giving (as percentages) for all nation combinations of dictators and receivers. 
// The x axis depicts the dictator nationality, whereas the bar colors represent the receiver nationality. 
// Error bars represent 95% confidence intervals.
// --------------------------------------------------------------------------------------------------------


use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
collapse DG, by (receiverCountry subject periode ingroup country)
collapse DG (sd) sd_DG = DG (count) n = DG, by (receiverCountry country)

gen xachis = receiverCountry 
replace xachis = receiverCountry+6 if country == 2
replace xachis = receiverCountry+12 if country == 3
replace xachis = receiverCountry+18 if country == 4
replace xachis = receiverCountry+24 if country == 5

gen hi_DG = DG + invttail(n-1,0.025)*(sd_DG / sqrt(n-1))
gen lo_DG = DG - invttail(n-1,0.025)*(sd_DG / sqrt(n-1))	
	
twoway ///
(bar DG xachis if receiverCountry == 1, barwidth(.9) color("green")) ///
(bar DG xachis if receiverCountry == 2, barwidth(.9) color("orange")) ///
(bar DG xachis if receiverCountry == 3, barwidth(.9) color("blue")) ///
(bar DG xachis if receiverCountry == 4, barwidth(.9) color("red")) ///
(bar DG xachis if receiverCountry == 5, barwidth(.9) color("black")) ///
(rcap hi_DG lo_DG xachis, lcolor(gs8)) ///
, ylab (0(10) 60) legend(row(1) order(0 "{bf:Receiver Nationality:}" 1 "Chile" 2 "Peru" 3 "Colombia" 4 "Venezuela" 5 "USA") pos(7)) ///
	xlab(3 "Chile" 9 "Peru" 15 "Colombia" 21 "Venezuela" 27 "USA") xtitle("Dictator Nationality") ///
	ytitle("Dictator Giving in %") ///
	scheme(turkismagenta) name(Figure1_DG_Giving, replace) 

// ----------------------------------------------------------------------------------------------------------------
// Results in the text: 
// ------------------- To explore potential differences in the extent of in-group favoritism between the different 
// nations (RQ2), we compared in-group favoritism between the national subsamples. We find highly significant (p < .001) 
// in-group favoritism for all four Latin American nations --- Chile (11.0\%), Peru (13.1\%), Colombia (14.1\%), and
// Venezuela (12.7\%) --- but only a small effect for the USA (2.8\%, p = .032). Post-hoc contrasts between all nations 
// show that the extent of in-group favoritism differs significantly between the USA and the four Latin American nations 
// (all four p´s < .03, Bonferroni-corrected for 10 tests). The Latin American nations did not differ
//  significantly from each other.	
// ----------------------------------------------------------------------------------------------------------------
use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
xtset subject
bysort country: xtmixed DG ingroup || subject: ingroup

gen ingroupbias = ownDG - DG
xtset subject

// all comparisons with Chile
forvalues x = 1/5 {
preserve
keep if country == `x' | country == 1
xtmixed ingroupbias country || subject: 
restore
}

// all comparisons with Peru
forvalues x = 1/5 {
preserve
keep if country == `x' | country == 2
xtmixed ingroupbias country || subject: 
restore
}

// all comparisons with Colombia
forvalues x = 1/5 {
preserve
keep if country == `x' | country == 3
xtmixed ingroupbias country || subject: 
restore
}

// all comparisons with Venezuela
forvalues x = 1/5 {
preserve
keep if country == `x' | country == 4
xtmixed ingroupbias country || subject: 
restore
}

// all comparisons with USA
forvalues x = 1/5 {
preserve
keep if country == `x' | country == 5
xtmixed ingroupbias country || subject: 
restore
}

// ----------------------------------------------------------------------------------------------------------
// Table 1. Uni- and multivariate analyses for the predictors of in-group favoritism (excluding US-sample)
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
center USA cUSA

xtset subject
eststo clear

// Univariate without controls
// ----------------------------
// H3a: Social Distance
xtmixed ingroupbias cOSIOdiff || subject: cOSIOdiff if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo
// H3b: Cultural Distance
xtmixed ingroupbias cnormHofstede || subject: cnormHofstede if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo
// H3d: SVS 
xtmixed ingroupbias cSVSangle || subject: cSVSangle if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo
// H3c: Activation of Common Identity
xtmixed ingroupbias cUSA || subject: cUSA if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo


// Univariate with controls
// ----------------------------  
xtset subject
// H3a: Social Distance
xtmixed ingroupbias cOSIOdiff crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cOSIOdiff if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo
// H3b: Cultural Distance
xtmixed ingroupbias cnormHofstede crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cnormHofstede if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo
// H3d: SVS 
xtmixed ingroupbias cSVSangle crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cSVSangle if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo
// H3c: Activation of Common Identity
xtmixed ingroupbias cUSA crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cUSA if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo

// Full model
// ----------------------------  
xtmixed ingroupbias cOSIOdiff cnormHofstede  cSVSangle cUSA crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle cUSA if OwnCountry != 0  & country != 5  & receiverCountry != 5
eststo


esttab using "Table 1_Univariate&Multivariate_Ingroup(excluding US).rtf", ar2 label star(+ .10 * .05 ** .01 *** .001) compress replace
// ------------------------------------------------------------------------------------------

// ----------------------------------------------------------------------------------------------------------------
// Results in the text: 
// -------------------  Correlations between the predictors and control variables were generally low (Appendix Table A6) and the 
// coefficients of the main predictors were essentially the same with and without inclusion of the demographic
// controls. In addition, none of the demographic variables was significantly correlated with ingroup favoritism 
// in tests across subjects. The highest correlation was .056 for education (coded numerically, \textit{p} = .090),
// but education did not correlate with the main predictors at all.
// ------------------------------------------------------------------------------------------


use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
gen ingroupbias = ownDG - DG
collapse education ingroupbias if OwnCountry != 0, by (subject country )
pwcorr education ingroupbias 

// ----------------------------------------------------------------------------------------------------------------
// Results in the text: 
// ------------------- To understand this unexpected result better, we analyzed whether the presence of a US out-group decreases social
// distance between individuals from different Latin American countries, by activating a supranational Latin American in-group as
// intended. Results reveal that Latin Americans did not feel closer towards Latin American out-group partners in the presence of a US
// American out-group, \textit{${\beta}$} = 0.11, \textit{z} = 0.90, \textit{p} = .37 (A5 column 3), which would be required for an effect on in-group
// favoritism to emerge.
// ------------------------------------------------------------------------------------------

// ------------------------------------------------------------------------------------------
// Table 2  Multivariate analyses for the predictors of DG giving in in-group and out-group interactions both including/excluding subjects from the US.       
//     
// We find strong evidence for national in-group favoritism for the overall sample, in that participants give 11.06% (p < .001, see regression constant Table 1) more to national in-groups as compared to national out-groups (RQ1). 
// ------------------------------------------------------------------------------------------

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear

gen realincome = 125 if income == 1
replace realincome = 375 if income == 2
replace realincome = 750 if income == 3
replace realincome = 1250 if income == 4
replace realincome = 1750 if income == 5
replace realincome = 2500 if income == 6
replace realincome = 3500 if income == 7

gen ingroupbias = ownDG - DG
center SVSangle cSVSangle
center female cfemale
center age  cage
center education  ceducation
center OSIO cOSIO
center normHofstede cnormHofstede
center OSIOdiff cOSIOdiff
center USA cUSA
center realincome crealincome
center contact ccontact

tabulate education, generate(education)

center education2 chighschool
center education3 cuniversity

eststo clear
xtset subject

// DG ingroup (without US participants)
reg DG cOSIO cnormHofstede  cSVSangle cUSA crealincome cage cfemale chighschool cuniversity if OwnCountry == 0  & country != 5  & receiverCountry != 5
eststo
// DG ingroup (with US participants)
reg DG cOSIO cnormHofstede  cSVSangle crealincome cage cfemale chighschool cuniversity if OwnCountry == 0  
eststo

// DG outgroup (without US participants)
xtmixed DG cOSIOdiff cnormHofstede  cSVSangle cUSA crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle cUSA if OwnCountry != 0   & country != 5  & receiverCountry != 5
eststo
// DG outgroup (with US participants)
xtmixed DG cOSIOdiff cnormHofstede  cSVSangle crealincome cage cfemale chighschool cuniversity i.country i.receiverCountry || subject: cOSIOdiff cnormHofstede  cSVSangle  if OwnCountry != 0  
eststo

esttab using "Table 2_Multivatriate_DG.rtf", ar2 label star(+ .10 * .05 ** .01 *** .001) compress replace


// ------------------------------------------------------------------------------------------	
// Figure 3 Histograms showing distributions of Dictator Game giving (as percentages) for each national subsample in in-group (filled-colored bars) and out-group (white bars) interactions. The x-axis depicts the amount given.
// ------------------------------------------------------------------------------------------

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear

egen DGcat = cut(DG), at(0(10)110)
collapse (count) n = SVSself, by(DGcat country ingroup)

bysort country ingroup: egen sum = sum(n)

gen p = 100/sum*n
replace DGcat = DGcat+3 if ingroup == 1
{
preserve
keep if country == 1
twoway (bar p DGcat if ingroup == 0, lcolor(green)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p DGcat if ingroup == 1, color(green) barwidth(4)), ///
graphr(fc(white)) plotregion(color(white)) ///
title(Chile) ///
xtitle("DG giving", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(tiny) ) ///
ytitle("Proportion of people (in %)", margin(medium) size(small)) ///
ylab(, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Chile, replace)  
restore

preserve
keep if country == 2
twoway (bar p DGcat if ingroup == 0, lcolor(orange)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p DGcat if ingroup == 1, color(orange) barwidth(4)), ///
graphr(fc(white)) plotregion(color(white)) ///
title(Peru) ///
xtitle("DG giving", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin)labsize(tiny)) ///
ytitle("Proportion of people (in %)", margin(medium) size(small)) ///
ylab(, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Peru, replace)  
restore

preserve
keep if country == 3
twoway (bar p DGcat if ingroup == 0, lcolor(blue)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p DGcat if ingroup == 1, color(blue) barwidth(4)), ///
graphr(fc(white)) plotregion(color(white)) ///
title(Colombia) ///
xtitle("DG giving", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(tiny)) ///
ytitle("Proportion of people (in %)", margin(medium) size(small)) ///
ylab(, nogrid tp(crossing) tlwidth(vvvthin)) ///
legend (off) xsize(4) ysize (4) name(Colombia, replace)  
restore

preserve
keep if country == 4
twoway (bar p DGcat if ingroup == 0, lcolor(red)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p DGcat if ingroup == 1, color(red) barwidth(4)), ///
graphr(fc(white)) plotregion(color(white)) ///
title(Venezuela) ///
xtitle("DG giving", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(tiny)) ///
ytitle("Proportion of people (in %)", margin(medium)size(small)) ///
ylab(, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(Venezuela, replace)  
restore

preserve
keep if country == 5
twoway (bar p DGcat if ingroup == 0, lcolor(black)lwidth(thin) fc(none)  barwidth(4)) ///
(bar p DGcat if ingroup == 1, color(black) barwidth(4)), ///
graphr(fc(white)) plotregion(color(white)) ///
title(USA) ///
xtitle("DG giving", margin(medium) size(small)) ///
xlab(0(10) 100, nogrid tp(crossing) tlwidth(vvvthin) labsize(tiny)) ///
ytitle("Proportion of people (in %)", margin(medium)size(small)) ///
ylab(, nogrid tp(crossing) tlwidth(vvvthin) ) ///
legend (off) xsize(4) ysize (4) name(USA, replace)  
restore

}
graph combine Chile Peru Colombia Venezuela USA, cols(3) ycommon title("") xsize(10) ysize(8) iscale(0.7) graphregion(margin(zero))

// ----------------------------------------------------------------------------------------------------------------
// Results in the text: 
// -------------------  When interacting with in-group members, the relative majority of dictators (ranging from 49-63%, depending on the dictator nation) chose an equal split. For dictators from the USA, only a 6% decrease of this equal split rate is observed when facing members of the out-group. However, this drop is much more pronounced (18-21%) for all Latin American countries, which seems to be the driving factor for the observed differences in in-group favoritism. 
use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
bysort ingroup country : tab DG


// ----------------------------------------------------------------------------------------------------------------
// Results in the text: 
// ------------------- An ideal individualist (SVS\textsubscript{angle} = 0°) contributed on
// average 12.6\% less in in-group and 16.6\% less in out-group interactions than an ideal cooperator (SVS\textsubscript{angle} =
// 45°). 

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
xtset subject
xtmixed DG SVSangle || subject: SVSangle if OwnCountry != 0 // outgroup DG
eststo
reg DG SVSangle if OwnCountry == 0 // ingroup DG
eststo

disp (.37*45+27.2)-27.2
disp (.28*45+41.3)-41.3



// ----------------------------------------------------------------------------------------------------------------
// Results in the text: 
// -------------------Remarkably, the coefficient of SVS\textsubscript{angle} for giving behavior in the DG was between 2.6 to 4.6 times higher in the
// US sample compared to the individual Latin American samples. 

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
xtset subject
bysort country: xtmixed DG SVSangle || subject: SVSangle  // comparison to the USA

// Chile:     .3445938 
// Peru:      .1977783
// Colombia:  .2529678 
// Venezuela: .3479649
// USA:       .9064722

disp 1/.3445938 *  .9064722
disp 1/.1977783 *  .9064722
disp 1/.2529678 *  .9064722
disp 1/.3479649 *  .9064722


// ----------------------------------------------------------------------------------------------------------------
// Results in the text: 
// ------------------- A multilevel linear random effects regression with random intercepts and
// slopes for SVS\textsubscript{angle} as well as its interaction with dictator country (Latin vs.\ USA) supports this finding, \textit{ß} =
// $-$.62, \textit{z} = $-$3.86, \textit{p} = {\textless}.001, for the interaction (not corrected for other interactions that might have been
// examined).

use "$analysis\IngroupFavoritism_LatinAmerica.dta", clear
gen latin = 0 
replace latin = 1 if country < 5

center latin clatin
center SVSangle cSVSangle
gen  inter = cSVSangle*clatin

xtset subject
xtmixed DG inter cSVSangle clatin || subject: SVSangle inter  // comparison to the USA






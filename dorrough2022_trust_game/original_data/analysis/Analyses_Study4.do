**************************************************************************************************************************************************************
**************************************************************************************************************************************************************
*****Caring about (COVID-19 related) social issues as a signal of trustworthiness: a direct as well as conceptual replication of Zlatev (2019) ***************
**************************************************************************************************************************************************************
**************************************************************************************************************************************************************
*************************************************************Dorrough et al., 2019****************************************************************************
**************************************************************************************************************************************************************
**************************************************************************************************************************************************************
****************************************************************Study 4***************************************************************************************
**************************************************************************************************************************************************************
**************************************************************************************************************************************************************
***********************************************************Last changed: 21 November 2021*********************************************************************
**************************************************************************************************************************************************************
/*
clear
*** set directory
cd "C:\Users\Angela Dorrough\Desktop\Projekte\Zlatev\Study 4\Data and Analyses"

*** import and clean raw data
*T1
import excel "C:\Users\Angela Dorrough\Desktop\Projekte\Zlatev\Study 4\Data and Analyses\T1.xlsx", sheet("Sheet0") firstrow
**** delete participants without consent
drop if Consent == 2
** delete unnecessary variables
drop StartDate- Consent

*** search for duplicates and delete second observation
sort psID
quietly bysort psID: gen dup = cond(_N==1,0,_n)
drop if psID == "5470406774880" & dup == 2
drop dup
save T1.dta, replace

*** import T2 
*trustees
clear 
import excel "C:\Users\Angela Dorrough\Desktop\Projekte\Zlatev\Study 4\Data and Analyses\T2_trustees.xlsx", sheet("Sheet0") firstrow
**** delete participants without consent
drop if Consent == 2
drop StartDate- Consent
*** generate role
gen trustor = 0
save T2_trustees.dta, replace
*trustors
clear
import excel "C:\Users\Angela Dorrough\Desktop\Projekte\Zlatev\Study 4\Data and Analyses\T2_trustors.xlsx", sheet("Sheet0") firstrow
**** delete participants without consent
drop if Consent == 2
drop StartDate- Consent
*** generate role
gen trustor = 1
save T2_trustors.dta, replace
*** merge trustees and trustors
clear
use T2_trustees
append using T2_trustors.dta
*** search for duplicates and delete second observation
quietly bysort psID: gen dup = cond(_N==1,0,_n)
drop if psID == "5470406774880" & dup == 2
drop dup
save T2_all_raw.dta, replace
*****merge with T1 data
clear
use T1
merge 1:1 psID using T2_all_raw 
*** drop all participants with only T1
drop if FreeSp_Trust_Ben1 == .
*** gen participant indicator
gen participant = _n
drop _merge SC0

***********************************************************************************clean and reshape data file

*** drop variables not necessary for the superordinate project

drop Stability_FreeSpeech_Ben1- Participant_Stabilit_5
drop Amb_Issue_1_1- Amb_Issue_4_3
drop StabilityA- Amb_4_intro
drop Trustee_U1- Trustee_Transfer_3
drop W_Trust_Ben1- Z_Trust_High_Int3
drop Trustor_U1- Trustor_U4
drop CaringLevelB1Name- CaringLevelB10Name

*(Issue1 = Freedom of speech; Issue2 = Abortion; Issue3 = WindTurbines; Issue4 = Euthanasia; Issue5 = Cloning; Issue6 = Hand Washing; Issue7 = DigTeaching; Issue8 = HomeOffice; Issue9 = SeniorRes; Issue10 = PrivilegeVacc)

*** rename participant variables

**** rename participant stance
rename FreedomofSpeech_Stan part_stance1
rename Abortion_Stance part_stance2
rename WindTurbines_Stance part_stance3
rename Euthanasia_Stance part_stance4
rename Cloning_Stance part_stance5
rename Handwashing_Stance part_stance6
rename DigTeaching_Stance part_stance7
rename HomeOffice_Stance part_stance8
rename VisitSeniorRes_Stanc part_stance9
rename PrivilegeVacc_Stanc part_stance10

**** rename participant caring
rename FreedomofSpeec_Carin part_caring1
rename Abortion_Caring part_caring2
rename WindTurbines_Caring part_caring3
rename Euthanasia_Caring part_caring4
rename Cloning_Caring part_caring5
rename Handwashing_Caring part_caring6
rename DigTeaching_Caring part_caring7
rename HomeOffice_Caring part_caring8
rename VisitSeniorRes_Carin part_caring9
rename PrivilegeVacc_Caring part_caring10

**** rename perceived controversy
rename Controversy_FreedomofSpeech part_controversy1
rename Controversy_Abortion part_controversy2
rename Controversy_WindTurbines part_controversy3
rename Controversy_Euthanasia part_controversy4
rename Controversy_Cloning part_controversy5
rename Controversy_Handwash part_controversy6
rename Controversy_DigitalTeaching part_controversy7
rename Controversy_HomeOffice part_controversy8
rename Controversy_VisitSeniors part_controversy9
rename Controversy_PrivilegesVacc part_controversy10

**** rename perceived familiarity
rename Familiarity_FreedomofSpeech part_familiarity1
rename Familiarity_Abortion part_familiarity2
rename Familiarity_WindTurbines part_familiarity3
rename Familiarity_Euthanasia part_familiarity4
rename Familiarity_Cloning part_familiarity5
rename Familiarity_Handwashing part_familiarity6
rename Familiarity_DigitalTeaching part_familiarity7
rename Familiarity_HomeOffice part_familiarity8
rename Familiarity_VisitSeniors part_familiarity9
rename Familiarity_PrivilegesVacc part_familiarity10

**** generate and rename trust ratings 
*(Issue1 = Freedom of speech; Issue2 = Abortion; Issue3 = WindTurbines; Issue4 = Euthanasia; Issue5 = Cloning; Issue6 = Hand Washing; Issue7 = DigTeaching; Issue8 = HomeOffice; Issue9 = SeniorRes; Issue10 = PrivilegeVacc)
*** ben1 = likeable; ben2 = friendly; ben3 = selfish; integ1 = integer; integ2=  trust; integ3 = honest

rename FreeSp_Trust_Ben1 likeable1
rename FreeSp_Trust_Ben2 friendly1 
rename FreeSp_Trust_Ben3 selfish1
gen benevolence1 = (likeable1+ friendly1+ (8-selfish1)) / 3

rename Abortion_Trust_Ben1 likeable2
rename Abortion_Trust_Ben2 friendly2
rename Abortion_Trust_Ben3 selfish2
gen benevolence2  = (likeable2+ friendly2+ (8-selfish2)) / 3

rename WindTur_Trust_Ben1 likeable3
rename WindTur_Trust_Ben2 friendly3
rename WindTur_Trust_Ben3 selfish3
gen benevolence3  = (likeable3+ friendly3 + (8-selfish3)) / 3

rename Euthan_Trust_Ben1 likeable4
rename Euthan_Trust_Ben2 friendly4
rename Euthan_Trust_Ben3 selfish4
gen benevolence4  = (likeable4+ friendly4 + (8-selfish4)) / 3

rename Cloning_Trust_Ben1 likeable5
rename Cloning_Trust_Ben2 friendly5
rename Cloning_Trust_Ben3 selfish5
gen benevolence5  = (likeable5+ friendly5 + (8-selfish5)) / 3

rename Handwash_Trust_Ben1 likeable6
rename Handwash_Trust_Ben2 friendly6
rename Handwash_Trust_Ben3 selfish6
gen benevolence6  = (likeable6+ friendly6 + (8-selfish6)) / 3

rename DigTeach_Trust_Ben1 likeable7
rename DigTeach_Trust_Ben2 friendly7
rename DigTeach_Trust_Ben3 selfish7
gen benevolence7  = (likeable7+ friendly7 + (8-selfish7)) / 3

rename HomeOff_Trust_Ben1 likeable8
rename HomeOff_Trust_Ben2 friendly8
rename HomeOff_Trust_Ben3 selfish8
gen benevolence8  = (likeable8+ friendly8 + (8-selfish8)) / 3

rename VisitSen_Trust_Ben1 likeable9
rename VisitSen_Trust_Ben2 friendly9
rename VisitSen_Trust_Ben3 selfish9
gen benevolence9  = (likeable9+ friendly9 + (8-selfish9)) / 3

rename PrivVacc_Trust_Ben1 likeable10
rename PrivVacc_Trust_Ben2 friendly10
rename PrivVacc_Trust_Ben3 selfish10
gen benevolence10  = (likeable10+ friendly10 + (8-selfish10)) / 3

*** ben1 = likeable; ben2 = friendly; ben3 = selfish; integ1 = integer; integ2=  trust; integ3 = honest

rename FreeSp_Trust_Int1 integer1
rename FreeSp_Trust_Int2 trust1 
rename FreeSp_Trust_Int3 honest1
gen integrity1 = (integer1 +trust1 +honest1) / 3

rename Abortion_Trust_Int1 integer2
rename Abortion_Trust_Int2 trust2 
rename Abortion_Trust_Int3 honest2
gen integrity2 = (integer2 +trust2 +honest2) / 3

rename WindTur_Trust_Int1 integer3
rename WindTur_Trust_Int2 trust3 
rename WindTur_Trust_Int3 honest3
gen integrity3 = (integer3 +trust3 +honest3) / 3

rename Euthan_Trust_Int1 integer4
rename Euthan_Trust_Int2 trust4 
rename Euthan_Trust_Int3 honest4
gen integrity4 = (integer4 +trust4 +honest4) / 3

rename Cloning_Trust_Int1 integer5
rename Cloning_Trust_Int2 trust5 
rename Cloning_Trust_Int3 honest5
gen integrity5 = (integer5 +trust5 +honest5) / 3

rename Handwash_Trust_Int1 integer6
rename Handwash_Trust_Int2 trust6 
rename Handwash_Trust_Int3 honest6
gen integrity6 = (integer6 +trust6 +honest6) / 3

rename DigTeach_Trust_Int1 integer7
rename DigTeach_Trust_Int2 trust7 
rename DigTeach_Trust_Int3 honest7
gen integrity7 = (integer7 +trust7 +honest7) / 3

rename HomeOff_Trust_Int1 integer8
rename HomeOff_Trust_Int2 trust8 
rename HomeOff_Trust_Int3 honest8
gen integrity8 = (integer8 +trust8 +honest8) / 3

rename VisitSen_Trust_Int1 integer9
rename VisitSen_Trust_Int2 trust9
rename VisitSen_Trust_Int3 honest9
gen integrity9 = (integer9 +trust9 +honest9) / 3

rename PrivVacc_Trust_Int1 integer10
rename PrivVacc_Trust_Int2 trust10
rename PrivVacc_Trust_Int3 honest10
gen integrity10 = (integer10 +trust10 +honest10) / 3

****** target caring
destring CaringLevelA, replace
rename CaringLevelA target_caring1
destring CaringLevelB, replace
rename CaringLevelB target_caring2
destring CaringLevelC, replace
rename CaringLevelC target_caring3
destring CaringLevelD, replace
rename CaringLevelD target_caring4
destring CaringLevelE, replace
rename CaringLevelE target_caring5
destring CaringLevelF, replace
rename CaringLevelF target_caring6
destring CaringLevelG, replace
rename CaringLevelG target_caring7
destring CaringLevelH, replace
rename CaringLevelH target_caring8
destring CaringLevelI, replace
rename CaringLevelI target_caring9
destring CaringLevelJ, replace
rename CaringLevelJ target_caring10

gen target_stance1 = 2
replace target_stance1 = 1 if StanceA == "legal"
gen target_stance2 = 2
replace target_stance2 = 1 if StanceB == "legal"
gen target_stance3 = 2
replace target_stance3 = 1 if StanceC == "legal"
gen target_stance4 = 2
replace target_stance4 = 1 if StanceD == "legal"
gen target_stance5 = 2
replace target_stance5 = 1 if StanceE == "legal"
gen target_stance6 = 2
replace target_stance6 = 1 if StanceF == "dafür"
replace target_stance6 = 1 if StanceF == "legal"
gen target_stance7 = 2
replace target_stance7 = 1 if StanceG == "dafür"
replace target_stance7 = 1 if StanceG == "legal"
gen target_stance8 = 2
replace target_stance8 = 1 if StanceH == "dafür"
replace target_stance8 = 1 if StanceH == "legal"
gen target_stance9 = 2
replace target_stance9 = 1 if StanceI == "dafür"
replace target_stance9 = 1 if StanceI == "legal"
gen target_stance10 = 2
replace target_stance10 = 1 if StanceJ == "dafür"
replace target_stance10 = 1 if StanceJ == "legal"
drop StanceA- CaringLevelJName

***** trustor transfers
destring Trustor_Transfer_B1, replace
rename Trustor_Transfer_B1 transfer1
destring Trustor_Transfer_B2, replace
rename Trustor_Transfer_B2 transfer2
destring Trustor_Transfer_B3, replace
rename Trustor_Transfer_B3 transfer3
destring Trustor_Transfer_B4, replace
rename Trustor_Transfer_B4 transfer4
destring Trustor_Transfer_B5, replace
rename Trustor_Transfer_B5 transfer5
destring Trustor_Transfer_B6, replace
rename Trustor_Transfer_B6 transfer6
destring Trustor_Transfer_B7, replace
rename Trustor_Transfer_B7 transfer7
destring Trustor_Transfer_B8, replace
rename Trustor_Transfer_B8 transfer8
destring Trustor_Transfer_B9, replace
rename Trustor_Transfer_B9 transfer9
destring Trustor_Transfer_B10, replace
rename Trustor_Transfer_B10 transfer10

**** trustor belief
destring Trustor_Back_B1, replace
rename Trustor_Back_B1 belief1
destring Trustor_Back_B2, replace
rename Trustor_Back_B2 belief2
destring Trustor_Back_B3, replace
rename Trustor_Back_B3 belief3
destring Trustor_Back_B4, replace
rename Trustor_Back_B4 belief4
destring Trustor_Back_B5, replace
rename Trustor_Back_B5 belief5
destring Trustor_Back_B6, replace
rename Trustor_Back_B6 belief6
destring Trustor_Back_B7, replace
rename Trustor_Back_B7 belief7
destring Trustor_Back_B8, replace
rename Trustor_Back_B8 belief8
destring Trustor_Back_B9, replace
rename Trustor_Back_B9 belief9
destring Trustor_Back_B10, replace
rename Trustor_Back_B10 belief10

**** trustee caring
rename CaringLevelB1 trustee_caring1
rename CaringLevelB2 trustee_caring2
rename CaringLevelB3 trustee_caring3
rename CaringLevelB4 trustee_caring4
rename CaringLevelB5 trustee_caring5
rename CaringLevelB6 trustee_caring6
rename CaringLevelB7 trustee_caring7
rename CaringLevelB8 trustee_caring8
rename CaringLevelB9 trustee_caring9
rename CaringLevelB10 trustee_caring10

**** trustee stance
gen trustee_stance1 = .
replace trustee_stance1 = 1 if StanceB1 == "legal"
replace trustee_stance1 = 2 if StanceB1 == "illegal"
gen trustee_stance2 = .
replace trustee_stance2 = 1 if StanceB2 == "legal"
replace trustee_stance2 = 2 if StanceB2 == "illegal"
gen trustee_stance3 = .
replace trustee_stance3 = 1 if StanceB3 == "legal"
replace trustee_stance3 = 2 if StanceB3 == "illegal"
gen trustee_stance4 = .
replace trustee_stance4 = 1 if StanceB4 == "legal"
replace trustee_stance4 = 2 if StanceB4 == "illegal"
gen trustee_stance5 = .
replace trustee_stance5 = 1 if StanceB5 == "legal"
replace trustee_stance5 = 2 if StanceB5 == "illegal"
gen trustee_stance6 = .
replace trustee_stance6 = 1 if StanceB6 == "legal"
replace trustee_stance6 = 2 if StanceB6 == "illegal"
gen trustee_stance7 = .
replace trustee_stance7 = 1 if StanceB7 == "legal"
replace trustee_stance7 = 2 if StanceB7 == "illegal"
gen trustee_stance8 = .
replace trustee_stance8 = 1 if StanceB8 == "legal"
replace trustee_stance8 = 2 if StanceB8 == "illegal"
gen trustee_stance9 = .
replace trustee_stance9 = 1 if StanceB9 == "legal"
replace trustee_stance9 = 2 if StanceB9 == "illegal"
gen trustee_stance10 = .
replace trustee_stance10 = 1 if StanceB10 == "legal"
replace trustee_stance10 = 2 if StanceB10 == "illegal"

**** reshape data
reshape long part_stance part_caring part_controversy part_familiarity benevolence integrity target_caring target_stance transfer belief trustee_caring trustee_stance likeable friendly selfish integer trust honest, i(participant) j(issue)
destring trustee_caring, replace
drop StanceB1- StanceB10

*** generate participant target agreement
gen agreement = 0
replace agreement = 1 if part_stance == target_stance
*** generate trustee agreement
gen par_stance_TG = .
replace par_stance_TG = part_stance if issue == 3
bysort participant: egen part_stance_TG = max(par_stance_TG)
gen agreement2 = 0
replace agreement2 = 1 if part_stance_TG == trustee_stance

*** sort variables
order psID participant Age Gender trustor part_stance part_caring part_controversy part_familiarity target_stance target_caring agreement benevolence integrity trustee_stance trustee_caring transfer belief

gen percent_return = 0
replace percent_return = belief/(transfer*3) if transfer !=0

*** gen indicator for COVID issue
gen COVID = 0
replace COVID = 1 if issue > 5

*** rename items
rename likeable nice
rename friendly kind 

save Study4.dta, replace
export excel using "Study4_clean", sheetreplace firstrow(variables) keepcellfmt
*/

********************************************************************************+start analyses from here*************************
**** set directory and insheet data
clear
cd "C:\Users\Angela Dorrough\Desktop\Projekte\Zlatev\Study 4\Data and Analyses"
use Study4
qui log using Study4.smcl, replace

*** Cronbach alpha for benevolence-based and integrity-based trustworthiness
summarize integrity
alpha trust honest integer, item
summarize benevolence
alpha kind nice selfish, item
*** correlation between integrity and benevolence
corr integrity benevolence

********* Models reported in Table 4
egen z_care = std(target_caring)
egen z_agree = std(agreement)
egen z_integ = std(integrity)
egen z_bene = std(benevolence)
egen z_transfer = std(transfer)
egen z_trcare = std(trustee_caring)
egen z_agree2 = std(agreement2)

reg z_integ z_care z_agree, cluster (participant)
reg z_bene z_care z_agree, cluster (participant)
reg z_transfer z_trcare z_agree2, cluster(participant)

***** Robustness checks using binary outcome / excluding transfers of 0
gen new_transfer = 0
replace new_transfer = 1 if transfer !=0
egen z_new_transfer = std(new_transfer)
logistic new_transfer trustee_caring agreement2 , cluster(participant)
**** exclude transfers of 0 
reg z_transfer z_trcare z_agree2 if transfer !=0, cluster(participant)

************** moderator effects
****** interaction with controversy
egen z_contro = std(part_controversy)
xi3:reg z_integ z_care*z_contro z_agree, cluster (participant)
xi3:reg z_bene z_care*z_contro z_agree, cluster (participant)

****** interaction with familiarity
egen z_familiar = std(part_familiarity)
xi3:reg z_integ z_care*z_familiar z_agree, cluster (participant)
xi3:reg z_bene z_care*z_familiar z_agree, cluster (participant)

****** interaction with participant caring
egen z_pcare = std(part_caring)
xi3:reg z_integ z_care*z_pcare z_agree
xi3:reg z_bene z_care*z_pcare z_agree

***** interaction with agreement
xi3:reg z_integ z_pcare z_care*z_agree
xi3:reg z_bene z_pcare z_care*z_agree

**** models for mini-meta
reg integrity target_caring agreement, vce(ols)
estat esize
reg benevolence target_caring agreement, vce(ols)
estat esize
reg transfer trustee_caring agreement2, vce(ols)
estat esize

******** graph 1 for meta - integrity based trust 
preserve
clear

input str10 Study r n  lci uci 
"Zlatev 1" .271  1007 .213 .326 
"Zlatev 2" .201  996  .140 .258 
"Zlatev 3"  .282  842   .220  .342 
"Zlatev 4" .231 596  .177 .283 
"Study 1" .339  513  .261 .410
"Study 2" .185  283 .135 .234 
"Study 3" .196  291  .146 .244
"Study 4" .162 210  .120 .203 
end

gen SEr =  (uci-lci) / 3.92
drop lci uci

metan r SEr, lcols(Study) rcols(n) astext(85) xlabels(0(.25).5) name(forestfixd, replace) title(Integrity-based trustworthiness, size(small) color(black)) graphregion(color(white)) effect("Correlation") wgt(n)

graph save forest1, replace
restore

******** graph 2 for meta - benevolence based trustworthiness
preserve
clear

input str10 Study r n lci uci 
"Zlatev 1" .280 1007 .223 .334
"Zlatev 2" .111 996 .050 .172
"Zlatev 3" .249 842 .184 .309
"Zlatev 4" .201  596 .145 .253
"Study 1" .216 513 .132 .295
"Study 2" .123  283 .071 .173
"Study 3" .217  291 .168 .265
"Study 4" .135 210 .093 .176
end

gen SEr =  (uci-lci) / 3.92
drop lci uci

metan r SEr, lcols(Study) rcols(n) astext(85) xlabels(0(.25).5) name(forestfixd, replace) title(Benevolence-based trustworthiness, size(small) color(black)) graphregion(color(white)) effect("Correlation") wgt(n)

graph save forest2, replace
restore

******** graph 3 for meta - behavioral trust
preserve
clear

input str10 Study r n lci uci 
"Zlatev 3" .116 842 .035 .194
"Zlatev 4" .219  596 .145 .253
"Study 4" .173 197 .130 .215
end

gen SEr =  (uci-lci) / 3.92
drop lci uci

metan r SEr, lcols(Study) rcols(n) astext(85) xlabels(0(.25).5) name(forestfixd, replace) title(Behavioral trust, size(small) color(black)) graphregion(color(white)) effect("Correlation") wgt(n)

graph save forest3, replace
restore

*** interaction with COVID vs no-COVID (reported in the discussion)
xi3: reg integrity target_caring*COVID agreement*COVID, cluster (participant)
xi3: reg benevolence target_caring*COVID agreement*COVID, cluster (participant)

******************************************************************************additional analyses reported in the appendix
*******************************************************************Analyses reported in the appendix

**** descriptive reported in Table S1
bysort issue: summarize part_contro
bysort issue part_stance: summarize part_contro

*** Robustness check reported in Table S2
gen male = 0
replace male = 1 if Gender == 1
rename Age age

reg integrity target_caring agreement age male i.issue, vce(ols)
estat esize
reg benevolence target_caring agreement age male i.issue, vce(ols)
estat esize
reg transfer trustee_caring agreement2 age male, vce(ols)
estat esize

****** excluding the issue of hand washing (because a the programming error: "legal vs. illegal" used instead of "for vs. against)
reg z_integ z_care z_agree if issue !=6, cluster (participant)
reg z_bene z_care z_agree if issue !=6, cluster (participant)

***********************Trust Game Beliefs

*** Expected returns in a trust game (in %) excluding transfers of 0 
egen z_belief = std(percent_return)
egen z_trusteec = std (trustee_caring)
xi3: reg z_belief z_trusteec z_agree2 if transfer !=., cluster(participant)

*** same analyses excluding transfers of zero
xi3: reg z_belief z_trusteec z_agree2 if transfer !=. & transfer !=0, cluster(participant)
**** same analysis but with absolut returns
egen z_absbelief = std(belief)
xi3: reg z_absbelief z_trusteec z_agree2 if transfer !=., cluster(participant)
*** same analysis iexcluding transfers of zero
xi3: reg z_absbelief z_trusteec z_agree2 if transfer !=. & transfer !=0, cluster(participant)

*** interaction with controversy
xi3: reg z_belief z_trusteec*z_contro z_agree2 if transfer !=., cluster(participant)

log close
markdoc Study4.smcl, replace export(html)
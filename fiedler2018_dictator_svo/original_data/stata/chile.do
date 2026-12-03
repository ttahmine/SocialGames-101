clear
global Data_path "C:\Users\Susann Fiedler\Downloads\Latein Amerika Neu\Pre-processing Data (STATA)"          // the directory where all the choice data is stored
import delimited "C:\Users\Susann Fiedler\Downloads\Latein Amerika Neu\Raw data files for individual countries (csv)\rawdata_Chile.csv", delimiter(";") 
gen country = 1

// rename reaction time variables
//OsioFirst, No USA
rename rts4490805 rt_I1_OSIO_Baseline
rename rts4490806 rt_I1_OSIO_Chile
rename rts4490807 rt_I1_OSIO_Colom
rename rts4490808 rt_I1_OSIO_Peru
rename rts4490809 rt_I1_OSIO_Vene

rename rts4490831 rt_I1_DG_Baseline
replace rt_I1_DG_Baseline = rts4490829 if  rt_I1_DG_Baseline == 0
replace rt_I1_DG_Baseline = rts4490827 if  rt_I1_DG_Baseline == 0
rename rts4490834 rt_I1_DG_Chile
rename rts4490835 rt_I1_DG_Colom
rename rts4490836 rt_I1_DG_Peru
rename rts4490837 rt_I1_DG_Vene

//OsioFirst, USA

rename rts4490839 rt_I2_OSIO_Baseline
rename rts4490840 rt_I2_OSIO_Chile
rename rts4490841 rt_I2_OSIO_Colom
rename rts4490842 rt_I2_OSIO_Peru
rename rts4490843 rt_I2_OSIO_Vene
rename rts4490844 rt_I2_OSIO_USA

rename rts4490866 rt_I2_DG_Baseline
replace rt_I2_DG_Baseline = rts4490864 if  rt_I2_DG_Baseline  == 0
replace rt_I2_DG_Baseline = rts4490862  if  rt_I2_DG_Baseline  == 0

rename rts4490869 rt_I2_DG_Chile
rename rts4490870 rt_I2_DG_Colom
rename rts4490871 rt_I2_DG_Peru
rename rts4490872 rt_I2_DG_Vene
rename rts4490873 rt_I2_DG_USA

//DGFirst, No USA
rename  rts4490895  rt_II1_DG_Baseline
replace rt_II1_DG_Baseline = rts4490893 if  rt_II1_DG_Baseline  == 0
replace rt_II1_DG_Baseline = rts4490891 if  rt_II1_DG_Baseline  == 0

rename rts4490898 rt_II1_DG_Chile
rename rts4490899 rt_II1_DG_Colom
rename rts4490900 rt_II1_DG_Peru
rename rts4490901 rt_II1_DG_Vene

rename rts4490903 rt_II1_OSIO_Baseline
rename rts4490904 rt_II1_OSIO_Chile
rename rts4490905 rt_II1_OSIO_Colom
rename rts4490906 rt_II1_OSIO_Peru
rename rts4490907 rt_II1_OSIO_Vene

//DGFirst, USA
rename rts4490929  rt_II2_DG_Baseline
replace rt_II2_DG_Baseline = rts4490927 if  rt_II2_DG_Baseline == 0
replace rt_II2_DG_Baseline = rts4490925 if  rt_II2_DG_Baseline == 0

rename rts4490932 rt_II2_DG_Chile
rename rts4490933 rt_II2_DG_Colom
rename rts4490934 rt_II2_DG_Peru
rename rts4490935 rt_II2_DG_Vene
rename rts4490936 rt_II2_DG_USA

rename rts4490938 rt_II2_OSIO_Baseline
rename rts4490939 rt_II2_OSIO_Chile
rename rts4490940 rt_II2_OSIO_Colom
rename rts4490941 rt_II2_OSIO_Peru
rename rts4490942 rt_II2_OSIO_Vene
rename rts4490943 rt_II2_OSIO_USA


bro rt_II2_DG_Baseline rts4490927 rts4490925 





rename (i1_dg_vene ii1_dg_vene i2_dg_vene ii2_dg_vene ///
        i1_dg_peru ii1_dg_peru i2_dg_peru ii2_dg_peru  ///
		i1_dg_colom ii1_dg_colom i2_dg_colom ii2_dg_colom ///
		i1_dg_chile ii1_dg_chile i2_dg_chile ii2_dg_chile /// 
		i2_dg_usa ii2_dg_usa) /// 
		(I1_DG_Vene II1_DG_Vene I2_DG_Vene II2_DG_Vene ///
        I1_DG_Peru II1_DG_Peru I2_DG_Peru II2_DG_Peru  ///
		I1_DG_Colom II1_DG_Colom I2_DG_Colom II2_DG_Colom ///
		I1_DG_Chile II1_DG_Chile I2_DG_Chile II2_DG_Chile  ///
		I2_DG_USA II2_DG_USA)
		


rename (i1_osio_vene ii1_osio_vene i2_osio_vene ii2_osio_vene ///
        i1_osio_peru ii1_osio_peru i2_osio_peru  ii2_osio_peru ///
        i1_osio_colom ii1_osio_colom i2_osio_colom  ii2_osio_colom ///
        i1_osio_chile ii1_osio_chile i2_osio_chile  ii2_osio_chile ///
        i2_osio_usa  ii2_osio_usa)  ///
       (I1_OSIO_Vene II1_OSIO_Vene I2_OSIO_Vene II2_OSIO_Vene ///
        I1_OSIO_Peru II1_OSIO_Peru I2_OSIO_Peru  II2_OSIO_Peru ///
        I1_OSIO_Colom II1_OSIO_Colom I2_OSIO_Colom  II2_OSIO_Colom ///
        I1_OSIO_Chile II1_OSIO_Chile I2_OSIO_Chile  II2_OSIO_Chile ///
        I2_OSIO_USA  II2_OSIO_USA)  ///
		
		

*** gen Variable zur Bedingungszuordnung 
gen bed = 1 if order1_con1 != -77
replace bed = 2 if order1_con2 != -77
replace bed = 3 if order2_con1 != -77
replace bed = 4 if order2_con2 != -77

gen USA = 0
replace USA = 1 if bed == 2 | bed == 4

gen DGfirst = 0 if bed < 3 
replace DGfirst = 1 if bed > 2


* 1=Chile  2=Peru 3=Colombia 4=Venezuela  5=USA

/*mix in Condition 1
va	stage1	stage2	stage3	stage4 
1	Chile	Colom	Peru	Vene
2	Chile	Colom	Vene	Peru
3	Chile	Peru	Colom	Vene
4	Chile	Peru	Vene	Colom
5	Chile	Vene	Colom	Peru
6	Chile	vene	Peru	Colom


mix in Condition 2
va	stage1	stage2	stage3	stage4
1	Chile	Colom	USA		Vene
2	Chile	Colom	USA		Peru
3	Chile	Peru	USA		Vene
4	Chile	Peru	USA		Colom
5	Chile	Vene	USA		Peru
6	Chile	Vene	USA		Colom */


**** ÄNDERUNGEN AB HIER FÜR DIE GEWEILS ANDEREN LÄNDER +++++++++++++++++++++++++

* Gen stages 
// Stage1 MIT WEM SPIELT MAN ?
gen stage1 = country 

// Stage2 MIT WEM SPIELT MAN ? (hier einfach die 2 (wenn Peru das ingroup land ist), 3(wenn Columbia das ingroup land ist), 4(wenn Venezuela das ingroup land ist) mit 1 austauschen)
gen stage2 = 2 if mix == 3 | mix == 4
replace stage2 = 3 if mix == 1 | mix == 2
replace stage2 = 4 if mix == 5 | mix == 6

// Stage3 MIT WEM SPIELT MAN ?
gen stage3 = 2 if (mix == 1 & USA == 0) | (mix == 6 & USA == 0) 
replace stage3 = 3 if (mix == 3 & USA == 0) | (mix == 5 & USA == 0) 
replace stage3 = 4 if (mix == 2 & USA == 0) | (mix == 4 & USA == 0) 
replace stage3 = 5 if USA == 1

// Stage4 MIT WEM SPIELT MAN ?
gen stage4 = 2 if mix == 2 | mix == 5
replace stage4 = 3 if mix == 4 | mix == 6
replace stage4 = 4 if mix == 1 | mix == 3

* Gen Contributions 

// Stage0 Baseline time?
gen rt_DGstage0 = rt_I1_DG_Baseline if DGfirst == 0 & USA == 0 
replace rt_DGstage0 = rt_II1_DG_Baseline if DGfirst == 1 & USA == 0 
replace rt_DGstage0 = rt_I2_DG_Baseline if DGfirst == 0 & USA == 1 
replace rt_DGstage0 = rt_II2_DG_Baseline if DGfirst == 1 & USA == 1   

gen rt_OSIOstage0  = rt_I1_OSIO_Baseline if DGfirst == 0 & USA == 0 
replace rt_OSIOstage0  = rt_II1_OSIO_Baseline if DGfirst == 1 & USA == 0 
replace rt_OSIOstage0  = rt_I2_OSIO_Baseline if DGfirst == 0 & USA == 1
replace rt_OSIOstage0  = rt_II2_OSIO_Baseline if DGfirst == 1 & USA == 1

// Stage1 How much do I contribute?
gen DGstage1 = I1_DG_Chile if DGfirst == 0 & USA == 0 & stage1 == 1 
replace DGstage1 = II1_DG_Chile if DGfirst == 1 & USA == 0 & stage1 == 1 
replace DGstage1 = I2_DG_Chile if DGfirst == 0 & USA == 1 & stage1 == 1 
replace DGstage1 = II2_DG_Chile if DGfirst == 1 & USA == 1 & stage1 == 1  

// Stage1 How fast do I contribute?
gen rt_DGstage1 = rt_I1_DG_Chile if DGfirst == 0 & USA == 0 & stage1 == 1 
replace rt_DGstage1 = rt_II1_DG_Chile if DGfirst == 1 & USA == 0 & stage1 == 1 
replace rt_DGstage1 = rt_I2_DG_Chile if DGfirst == 0 & USA == 1 & stage1 == 1 
replace rt_DGstage1 = rt_II2_DG_Chile if DGfirst == 1 & USA == 1 & stage1 == 1  


// Stage2 WIEVIEL GEBE ICH?
gen DGstage2 = I1_DG_Peru if DGfirst == 0 & USA == 0 & stage2 == 2 
replace DGstage2 = II1_DG_Peru if DGfirst == 1 & USA == 0 & stage2 == 2 
replace DGstage2 = I2_DG_Peru if DGfirst == 0 & USA == 1 & stage2 == 2 
replace DGstage2 = II2_DG_Peru if DGfirst == 1 & USA == 1 & stage2 == 2 

replace DGstage2 = I1_DG_Colom if DGfirst == 0 & USA == 0 & stage2 == 3 
replace DGstage2 = II1_DG_Colom if DGfirst == 1 & USA == 0 & stage2 == 3 
replace DGstage2 = I2_DG_Colom if DGfirst == 0 & USA == 1 & stage2 == 3 
replace DGstage2 = II2_DG_Colom if DGfirst == 1 & USA == 1 & stage2 == 3 

replace DGstage2 = I1_DG_Vene if DGfirst == 0 & USA == 0 & stage2 == 4 
replace DGstage2 = II1_DG_Vene if DGfirst == 1 & USA == 0 & stage2 == 4 
replace DGstage2 = I2_DG_Vene if DGfirst == 0 & USA == 1 & stage2 == 4 
replace DGstage2 = II2_DG_Vene if DGfirst == 1 & USA == 1 & stage2 == 4


// Stage2 How fast do I contribute?
gen rt_DGstage2 = rt_I1_DG_Peru if DGfirst == 0 & USA == 0 & stage2 == 2 
replace rt_DGstage2 = rt_II1_DG_Peru if DGfirst == 1 & USA == 0 & stage2 == 2 
replace rt_DGstage2 = rt_I2_DG_Peru if DGfirst == 0 & USA == 1 & stage2 == 2 
replace rt_DGstage2 = rt_II2_DG_Peru if DGfirst == 1 & USA == 1 & stage2 == 2 

replace rt_DGstage2 = rt_I1_DG_Colom if DGfirst == 0 & USA == 0 & stage2 == 3 
replace rt_DGstage2 = rt_II1_DG_Colom if DGfirst == 1 & USA == 0 & stage2 == 3 
replace rt_DGstage2 = rt_I2_DG_Colom if DGfirst == 0 & USA == 1 & stage2 == 3 
replace rt_DGstage2 = rt_II2_DG_Colom if DGfirst == 1 & USA == 1 & stage2 == 3 

replace rt_DGstage2 = rt_I1_DG_Vene if DGfirst == 0 & USA == 0 & stage2 == 4 
replace rt_DGstage2 = rt_II1_DG_Vene if DGfirst == 1 & USA == 0 & stage2 == 4 
replace rt_DGstage2 = rt_I2_DG_Vene if DGfirst == 0 & USA == 1 & stage2 == 4 
replace rt_DGstage2 = rt_II2_DG_Vene if DGfirst == 1 & USA == 1 & stage2 == 4



// Stage3 WIEVIEL GEBE ICH?
gen DGstage3 = I1_DG_Peru if DGfirst == 0 & stage3 == 2 
replace DGstage3 = II1_DG_Peru if DGfirst == 1 & stage3 == 2 
replace DGstage3 = I1_DG_Colom if DGfirst == 0  & stage3 == 3 
replace DGstage3 = II1_DG_Colom if DGfirst == 1 & stage3 == 3 
replace DGstage3 = I1_DG_Vene if DGfirst == 0  & stage3 == 4 
replace DGstage3 = II1_DG_Vene if DGfirst == 1 & stage3 == 4 
replace DGstage3 = I2_DG_USA if DGfirst == 0 & stage3 == 5 
replace DGstage3 = II2_DG_USA if DGfirst == 1 & stage3 == 5

// Stage3 How fast do I contribute?
gen rt_DGstage3 = rt_I1_DG_Peru if DGfirst == 0 & stage3 == 2 
replace rt_DGstage3 = rt_II1_DG_Peru if DGfirst == 1 & stage3 == 2 
replace rt_DGstage3 = rt_I1_DG_Colom if DGfirst == 0  & stage3 == 3 
replace rt_DGstage3 = rt_II1_DG_Colom if DGfirst == 1 & stage3 == 3 
replace rt_DGstage3 = rt_I1_DG_Vene if DGfirst == 0  & stage3 == 4 
replace rt_DGstage3 = rt_II1_DG_Vene if DGfirst == 1 & stage3 == 4 
replace rt_DGstage3 = rt_I2_DG_USA if DGfirst == 0 & stage3 == 5 
replace rt_DGstage3 = rt_II2_DG_USA if DGfirst == 1 & stage3 == 5


// Stage4 WIEVIEL GEBE ICH?
gen DGstage4 = I1_DG_Peru if DGfirst == 0 & USA == 0 & stage4 == 2 
replace DGstage4 = II1_DG_Peru if DGfirst == 1 & USA == 0 & stage4 == 2 
replace DGstage4 = I2_DG_Peru if DGfirst == 0 & USA == 1 & stage4 == 2 
replace DGstage4 = II2_DG_Peru if DGfirst == 1 & USA == 1 & stage4 == 2 

replace DGstage4 = I1_DG_Colom if DGfirst == 0 & USA == 0 & stage4 == 3 
replace DGstage4 = II1_DG_Colom if DGfirst == 1 & USA == 0 & stage4 == 3 
replace DGstage4 = I2_DG_Colom if DGfirst == 0 & USA == 1 & stage4 == 3 
replace DGstage4 = II2_DG_Colom if DGfirst == 1 & USA == 1 & stage4 == 3 

replace DGstage4 = I1_DG_Vene if DGfirst == 0 & USA == 0 & stage4 == 4 
replace DGstage4 = II1_DG_Vene if DGfirst == 1 & USA == 0 & stage4 == 4 
replace DGstage4 = I2_DG_Vene if DGfirst == 0 & USA == 1 & stage4 == 4 
replace DGstage4 = II2_DG_Vene if DGfirst == 1 & USA == 1 & stage4 == 4

// Stage4 How fast do I contribute?
gen rt_DGstage4 = rt_I1_DG_Peru if DGfirst == 0 & USA == 0 & stage4 == 2 
replace rt_DGstage4 = rt_II1_DG_Peru if DGfirst == 1 & USA == 0 & stage4 == 2 
replace rt_DGstage4 = rt_I2_DG_Peru if DGfirst == 0 & USA == 1 & stage4 == 2 
replace rt_DGstage4 = rt_II2_DG_Peru if DGfirst == 1 & USA == 1 & stage4 == 2 

replace rt_DGstage4 = rt_I1_DG_Colom if DGfirst == 0 & USA == 0 & stage4 == 3 
replace rt_DGstage4 = rt_II1_DG_Colom if DGfirst == 1 & USA == 0 & stage4 == 3 
replace rt_DGstage4 = rt_I2_DG_Colom if DGfirst == 0 & USA == 1 & stage4 == 3 
replace rt_DGstage4 = rt_II2_DG_Colom if DGfirst == 1 & USA == 1 & stage4 == 3 

replace rt_DGstage4 = rt_I1_DG_Vene if DGfirst == 0 & USA == 0 & stage4 == 4 
replace rt_DGstage4 = rt_II1_DG_Vene if DGfirst == 1 & USA == 0 & stage4 == 4 
replace rt_DGstage4 = rt_I2_DG_Vene if DGfirst == 0 & USA == 1 & stage4 == 4 
replace rt_DGstage4 = rt_II2_DG_Vene if DGfirst == 1 & USA == 1 & stage4 == 4


* Gen Closeness
// Stage1 How close I am I?
gen OSIOstage1 = I1_OSIO_Chile if DGfirst == 0 & USA == 0 & stage1 == 1 
replace OSIOstage1 = II1_OSIO_Chile if DGfirst == 1 & USA == 0 & stage1 == 1 
replace OSIOstage1 = I2_OSIO_Chile if DGfirst == 0 & USA == 1 & stage1 == 1 
replace OSIOstage1 = II2_OSIO_Chile if DGfirst == 1 & USA == 1 & stage1 == 1  

// Stage1 How fast do I respond?
gen rt_OSIOstage1 = rt_I1_OSIO_Chile if DGfirst == 0 & USA == 0 & stage1 == 1 
replace rt_OSIOstage1 = rt_II1_OSIO_Chile if DGfirst == 1 & USA == 0 & stage1 == 1 
replace rt_OSIOstage1 = rt_I2_OSIO_Chile if DGfirst == 0 & USA == 1 & stage1 == 1 
replace rt_OSIOstage1 = rt_II2_OSIO_Chile if DGfirst == 1 & USA == 1 & stage1 == 1  

// Stage2 NAHE BIN ICH?
gen OSIOstage2 = I1_OSIO_Peru if DGfirst == 0 & USA == 0 & stage2 == 2 
replace OSIOstage2 = II1_OSIO_Peru if DGfirst == 1 & USA == 0 & stage2 == 2 
replace OSIOstage2 = I2_OSIO_Peru if DGfirst == 0 & USA == 1 & stage2 == 2 
replace OSIOstage2 = II2_OSIO_Peru if DGfirst == 1 & USA == 1 & stage2 == 2 

replace OSIOstage2 = I1_OSIO_Colom if DGfirst == 0 & USA == 0 & stage2 == 3 
replace OSIOstage2 = II1_OSIO_Colom if DGfirst == 1 & USA == 0 & stage2 == 3 
replace OSIOstage2 = I2_OSIO_Colom if DGfirst == 0 & USA == 1 & stage2 == 3 
replace OSIOstage2 = II2_OSIO_Colom if DGfirst == 1 & USA == 1 & stage2 == 3 

replace OSIOstage2 = I1_OSIO_Vene if DGfirst == 0 & USA == 0 & stage2 == 4 
replace OSIOstage2 = II1_OSIO_Vene if DGfirst == 1 & USA == 0 & stage2 == 4 
replace OSIOstage2 = I2_OSIO_Vene if DGfirst == 0 & USA == 1 & stage2 == 4 
replace OSIOstage2 = II2_OSIO_Vene if DGfirst == 1 & USA == 1 & stage2 == 4

// Stage2 How fast do I respond?
gen rt_OSIOstage2 = rt_I1_OSIO_Peru if DGfirst == 0 & USA == 0 & stage2 == 2 
replace rt_OSIOstage2 = rt_II1_OSIO_Peru if DGfirst == 1 & USA == 0 & stage2 == 2 
replace rt_OSIOstage2 = rt_I2_OSIO_Peru if DGfirst == 0 & USA == 1 & stage2 == 2 
replace rt_OSIOstage2 = rt_II2_OSIO_Peru if DGfirst == 1 & USA == 1 & stage2 == 2 

replace rt_OSIOstage2 = rt_I1_OSIO_Colom if DGfirst == 0 & USA == 0 & stage2 == 3 
replace rt_OSIOstage2 = rt_II1_OSIO_Colom if DGfirst == 1 & USA == 0 & stage2 == 3 
replace rt_OSIOstage2 = rt_I2_OSIO_Colom if DGfirst == 0 & USA == 1 & stage2 == 3 
replace rt_OSIOstage2 = rt_II2_OSIO_Colom if DGfirst == 1 & USA == 1 & stage2 == 3 

replace rt_OSIOstage2 = rt_I1_OSIO_Vene if DGfirst == 0 & USA == 0 & stage2 == 4 
replace rt_OSIOstage2 = rt_II1_OSIO_Vene if DGfirst == 1 & USA == 0 & stage2 == 4 
replace rt_OSIOstage2 = rt_I2_OSIO_Vene if DGfirst == 0 & USA == 1 & stage2 == 4 
replace rt_OSIOstage2 = rt_II2_OSIO_Vene if DGfirst == 1 & USA == 1 & stage2 == 4

// Stage3 NAHE BIN ICH?
gen OSIOstage3 = I1_OSIO_Peru if DGfirst == 0 & stage3 == 2 
replace OSIOstage3 = II1_OSIO_Peru if DGfirst == 1 & stage3 == 2 
replace OSIOstage3 = I1_OSIO_Colom if DGfirst == 0  & stage3 == 3 
replace OSIOstage3 = II1_OSIO_Colom if DGfirst == 1 & stage3 == 3 
replace OSIOstage3 = I1_OSIO_Vene if DGfirst == 0  & stage3 == 4 
replace OSIOstage3 = II1_OSIO_Vene if DGfirst == 1 & stage3 == 4 
replace OSIOstage3 = I2_OSIO_USA if DGfirst == 0 & stage3 == 5 
replace OSIOstage3 = II2_OSIO_USA if DGfirst == 1 & stage3 == 5

// Stage3 How fast do I respond?
gen rt_OSIOstage3 = rt_I1_OSIO_Peru if DGfirst == 0 & stage3 == 2 
replace rt_OSIOstage3 = rt_II1_OSIO_Peru if DGfirst == 1 & stage3 == 2 
replace rt_OSIOstage3 = rt_I1_OSIO_Colom if DGfirst == 0  & stage3 == 3 
replace rt_OSIOstage3 = rt_II1_OSIO_Colom if DGfirst == 1 & stage3 == 3 
replace rt_OSIOstage3 = rt_I1_OSIO_Vene if DGfirst == 0  & stage3 == 4 
replace rt_OSIOstage3 = rt_II1_OSIO_Vene if DGfirst == 1 & stage3 == 4 
replace rt_OSIOstage3 = rt_I2_OSIO_USA if DGfirst == 0 & stage3 == 5 
replace rt_OSIOstage3 = rt_II2_OSIO_USA if DGfirst == 1 & stage3 == 5

// Stage4 NAHE BIN ICH?
gen OSIOstage4 = I1_OSIO_Peru if DGfirst == 0 & USA == 0 & stage4 == 2 
replace OSIOstage4 = II1_OSIO_Peru if DGfirst == 1 & USA == 0 & stage4 == 2 
replace OSIOstage4 = I2_OSIO_Peru if DGfirst == 0 & USA == 1 & stage4 == 2 
replace OSIOstage4 = II2_OSIO_Peru if DGfirst == 1 & USA == 1 & stage4 == 2 

replace OSIOstage4 = I1_OSIO_Colom if DGfirst == 0 & USA == 0 & stage4 == 3 
replace OSIOstage4 = II1_OSIO_Colom if DGfirst == 1 & USA == 0 & stage4 == 3 
replace OSIOstage4 = I2_OSIO_Colom if DGfirst == 0 & USA == 1 & stage4 == 3 
replace OSIOstage4 = II2_OSIO_Colom if DGfirst == 1 & USA == 1 & stage4 == 3 

replace OSIOstage4 = I1_OSIO_Vene if DGfirst == 0 & USA == 0 & stage4 == 4 
replace OSIOstage4 = II1_OSIO_Vene if DGfirst == 1 & USA == 0 & stage4 == 4 
replace OSIOstage4 = I2_OSIO_Vene if DGfirst == 0 & USA == 1 & stage4 == 4 
replace OSIOstage4 = II2_OSIO_Vene if DGfirst == 1 & USA == 1 & stage4 == 4

// Stage3 How fast do I respond?
gen rt_OSIOstage4 = rt_I1_OSIO_Peru if DGfirst == 0 & USA == 0 & stage4 == 2 
replace rt_OSIOstage4 = rt_II1_OSIO_Peru if DGfirst == 1 & USA == 0 & stage4 == 2 
replace rt_OSIOstage4 = rt_I2_OSIO_Peru if DGfirst == 0 & USA == 1 & stage4 == 2 
replace rt_OSIOstage4 = rt_II2_OSIO_Peru if DGfirst == 1 & USA == 1 & stage4 == 2 

replace rt_OSIOstage4 = rt_I1_OSIO_Colom if DGfirst == 0 & USA == 0 & stage4 == 3 
replace rt_OSIOstage4 = rt_II1_OSIO_Colom if DGfirst == 1 & USA == 0 & stage4 == 3 
replace rt_OSIOstage4 = rt_I2_OSIO_Colom if DGfirst == 0 & USA == 1 & stage4 == 3 
replace rt_OSIOstage4 = rt_II2_OSIO_Colom if DGfirst == 1 & USA == 1 & stage4 == 3 

replace rt_OSIOstage4 = rt_I1_OSIO_Vene if DGfirst == 0 & USA == 0 & stage4 == 4 
replace rt_OSIOstage4 = rt_II1_OSIO_Vene if DGfirst == 1 & USA == 0 & stage4 == 4 
replace rt_OSIOstage4 = rt_I2_OSIO_Vene if DGfirst == 0 & USA == 1 & stage4 == 4 
replace rt_OSIOstage4 = rt_II2_OSIO_Vene if DGfirst == 1 & USA == 1 & stage4 == 4

save "$Data_path\chile.dta", replace

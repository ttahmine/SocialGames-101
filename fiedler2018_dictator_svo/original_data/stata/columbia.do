
clear
global Data_path "C:\Users\Susann Fiedler\Downloads\Latein Amerika Neu\Pre-processing Data (STATA)"          // the directory where all the choice data is stored
import delimited "C:\Users\Susann Fiedler\Downloads\Latein Amerika Neu\Raw data files for individual countries (csv)\rawdata_Colombia.csv", delimiter(";") 
gen country = 3

//OsioFirst, No USA
rename rts4495866 rt_I1_OSIO_Baseline
rename rts4495867 rt_I1_OSIO_Chile
rename rts4495868 rt_I1_OSIO_Colom
rename rts4495869 rt_I1_OSIO_Peru
rename rts4495870 rt_I1_OSIO_Vene

rename rts4495892  rt_I1_DG_Baseline
replace rt_I1_DG_Baseline = rts4495890 if  rt_I1_DG_Baseline == 0
replace rt_I1_DG_Baseline = rts4495888 if  rt_I1_DG_Baseline == 0

rename rts4495895 rt_I1_DG_Chile
rename rts4495896 rt_I1_DG_Colom
rename rts4495897 rt_I1_DG_Peru
rename rts4495898 rt_I1_DG_Vene

//OsioFirst, USA
rename rts4495900 rt_I2_OSIO_Baseline
rename rts4495901 rt_I2_OSIO_Chile
rename rts4495902 rt_I2_OSIO_Colom
rename rts4495903 rt_I2_OSIO_Peru
rename rts4495904 rt_I2_OSIO_Vene
rename rts4495905 rt_I2_OSIO_USA

rename rts4495927 rt_I2_DG_Baseline
replace rt_I2_DG_Baseline = rts4495925 if  rt_I2_DG_Baseline  == 0
replace rt_I2_DG_Baseline = rts4495923 if  rt_I2_DG_Baseline  == 0

rename rts4495930 rt_I2_DG_Chile
rename rts4495931 rt_I2_DG_Colom
rename rts4495932 rt_I2_DG_Peru
rename rts4495933 rt_I2_DG_Vene
rename rts4495934 rt_I2_DG_USA

//DGFirst, No USA
rename rts4495956 rt_II1_DG_Baseline
replace rt_II1_DG_Baseline = rts4495954 if  rt_II1_DG_Baseline  == 0
replace rt_II1_DG_Baseline = rts4495952 if  rt_II1_DG_Baseline  == 0 

rename rts4495959 rt_II1_DG_Chile
rename rts4495960 rt_II1_DG_Colom
rename rts4495961 rt_II1_DG_Peru
rename rts4495962 rt_II1_DG_Vene
rename rts4495964 rt_II1_OSIO_Baseline
rename rts4495965 rt_II1_OSIO_Chile
rename rts4495966 rt_II1_OSIO_Colom
rename rts4495967 rt_II1_OSIO_Peru
rename rts4495968 rt_II1_OSIO_Vene

//DGFirst, USA
rename rts4495990 rt_II2_DG_Baseline
replace rt_II2_DG_Baseline = rts4495988 if  rt_II2_DG_Baseline == 0
replace rt_II2_DG_Baseline = rts4495986 if  rt_II2_DG_Baseline == 0

rename rts4495993 rt_II2_DG_Chile
rename rts4495994 rt_II2_DG_Colom
rename rts4495995 rt_II2_DG_Peru
rename rts4495996 rt_II2_DG_Vene
rename rts4495997 rt_II2_DG_USA

rename rts4495999 rt_II2_OSIO_Baseline
rename rts4496000 rt_II2_OSIO_Chile
rename rts4496001 rt_II2_OSIO_Colom
rename rts4496002 rt_II2_OSIO_Peru
rename rts4496003 rt_II2_OSIO_Vene
rename rts4496004 rt_II2_OSIO_USA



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
1	Colom	Chile	Peru	Vene
2	Colom	Chile	Vene	Peru
3	Colom	Peru	Chile	Vene
4	Colom	Peru	Vene	Chile
5	Colom	Vene	Chile	Peru
6	Colom	Vene	Peru	Chile


mix in Condition 2
va	stage1	stage2	stage3	stage4
1	Colom	Chile	USA		Vene
2	Colom	Chile	USA		Peru
3	Colom	Peru	USA		Vene
4	Colom	Peru	USA		Chile
5	Colom	Vene	USA		Peru
6	Colom	Vene	USA		Chile */


**** COLOM

* Gen stages 

// Stage0 Baseline time?
gen rt_DGstage0 = rt_I1_DG_Baseline if DGfirst == 0 & USA == 0 
replace rt_DGstage0 = rt_II1_DG_Baseline if DGfirst == 1 & USA == 0 
replace rt_DGstage0 = rt_I2_DG_Baseline if DGfirst == 0 & USA == 1 
replace rt_DGstage0 = rt_II2_DG_Baseline if DGfirst == 1 & USA == 1   

gen rt_OSIOstage0  = rt_I1_OSIO_Baseline if DGfirst == 0 & USA == 0 
replace rt_OSIOstage0  = rt_II1_OSIO_Baseline if DGfirst == 1 & USA == 0 
replace rt_OSIOstage0  = rt_I2_OSIO_Baseline if DGfirst == 0 & USA == 1
replace rt_OSIOstage0  = rt_II2_OSIO_Baseline if DGfirst == 1 & USA == 1

 
// Stage1 MIT WEM SPIELT MAN ?
gen stage1 = country 

// Stage2 MIT WEM SPIELT MAN ? (hier einfach die 2 (wenn Peru das ingroup land ist), 3(wenn Columbia das ingroup land ist), 4(wenn Venezuela das ingroup land ist) mit 1 austauschen)
gen stage2 = 2 if mix == 3 | mix == 4
replace stage2 = 1 if mix == 1 | mix == 2
replace stage2 = 4 if mix == 5 | mix == 6

// Stage3 MIT WEM SPIELT MAN ?
gen stage3 = 2 if (mix == 1 & USA == 0) | (mix == 6 & USA == 0) 
replace stage3 = 1 if (mix == 3 & USA == 0) | (mix == 5 & USA == 0) 
replace stage3 = 4 if (mix == 2 & USA == 0) | (mix == 4 & USA == 0) 
replace stage3 = 5 if USA == 1

// Stage4 MIT WEM SPIELT MAN ?
gen stage4 = 2 if mix == 2 | mix == 5
replace stage4 = 1 if mix == 4 | mix == 6
replace stage4 = 4 if mix == 1 | mix == 3

* Gen Contributions 
// Stage1 WIEVIEL GEBE ICH?
gen DGstage1 = I1_DG_Colom if DGfirst == 0 & USA == 0 & stage1 == 3 
replace DGstage1 = II1_DG_Colom if DGfirst == 1 & USA == 0 & stage1 == 3 
replace DGstage1 = I2_DG_Colom if DGfirst == 0 & USA == 1 & stage1 == 3 
replace DGstage1 = II2_DG_Colom if DGfirst == 1 & USA == 1 & stage1 == 3  

// Stage1 How fast do I allocate?
gen rt_DGstage1 = rt_I1_DG_Colom if DGfirst == 0 & USA == 0 & stage1 == 3 
replace rt_DGstage1 = rt_II1_DG_Colom if DGfirst == 1 & USA == 0 & stage1 == 3 
replace rt_DGstage1 = rt_I2_DG_Colom if DGfirst == 0 & USA == 1 & stage1 == 3 
replace rt_DGstage1 = rt_II2_DG_Colom if DGfirst == 1 & USA == 1 & stage1 == 3  


// Stage2 WIEVIEL GEBE ICH?
gen DGstage2 = I1_DG_Peru if DGfirst == 0 & USA == 0 & stage2 == 2 
replace DGstage2 = II1_DG_Peru if DGfirst == 1 & USA == 0 & stage2 == 2 
replace DGstage2 = I2_DG_Peru if DGfirst == 0 & USA == 1 & stage2 == 2 
replace DGstage2 = II2_DG_Peru if DGfirst == 1 & USA == 1 & stage2 == 2 

replace DGstage2 = I1_DG_Chile if DGfirst == 0 & USA == 0 & stage2 == 1 
replace DGstage2 = II1_DG_Chile if DGfirst == 1 & USA == 0 & stage2 == 1 
replace DGstage2 = I2_DG_Chile if DGfirst == 0 & USA == 1 & stage2 == 1 
replace DGstage2 = II2_DG_Chile if DGfirst == 1 & USA == 1 & stage2 == 1 

replace DGstage2 = I1_DG_Vene if DGfirst == 0 & USA == 0 & stage2 == 4 
replace DGstage2 = II1_DG_Vene if DGfirst == 1 & USA == 0 & stage2 == 4 
replace DGstage2 = I2_DG_Vene if DGfirst == 0 & USA == 1 & stage2 == 4 
replace DGstage2 = II2_DG_Vene if DGfirst == 1 & USA == 1 & stage2 == 4

// Stage2 How fast do I contribute?
gen rt_DGstage2 = rt_I1_DG_Peru if DGfirst == 0 & USA == 0 & stage2 == 2 
replace rt_DGstage2 = rt_II1_DG_Peru if DGfirst == 1 & USA == 0 & stage2 == 2 
replace rt_DGstage2 = rt_I2_DG_Peru if DGfirst == 0 & USA == 1 & stage2 == 2 
replace rt_DGstage2 = rt_II2_DG_Peru if DGfirst == 1 & USA == 1 & stage2 == 2 

replace rt_DGstage2 = rt_I1_DG_Chile if DGfirst == 0 & USA == 0 & stage2 == 1 
replace rt_DGstage2 = rt_II1_DG_Chile if DGfirst == 1 & USA == 0 & stage2 == 1 
replace rt_DGstage2 = rt_I2_DG_Chile if DGfirst == 0 & USA == 1 & stage2 == 1 
replace rt_DGstage2 = rt_II2_DG_Chile if DGfirst == 1 & USA == 1 & stage2 == 1 

replace rt_DGstage2 = rt_I1_DG_Vene if DGfirst == 0 & USA == 0 & stage2 == 4 
replace rt_DGstage2 = rt_II1_DG_Vene if DGfirst == 1 & USA == 0 & stage2 == 4 
replace rt_DGstage2 = rt_I2_DG_Vene if DGfirst == 0 & USA == 1 & stage2 == 4 
replace rt_DGstage2 = rt_II2_DG_Vene if DGfirst == 1 & USA == 1 & stage2 == 4


// Stage3 WIEVIEL GEBE ICH?
gen DGstage3 = I1_DG_Peru if DGfirst == 0 & stage3 == 2 
replace DGstage3 = II1_DG_Peru if DGfirst == 1 & stage3 == 2 
replace DGstage3 = I1_DG_Chile if DGfirst == 0  & stage3 == 1 
replace DGstage3 = II1_DG_Chile if DGfirst == 1 & stage3 == 1 
replace DGstage3 = I1_DG_Vene if DGfirst == 0  & stage3 == 4 
replace DGstage3 = II1_DG_Vene if DGfirst == 1 & stage3 == 4 
replace DGstage3 = I2_DG_USA if DGfirst == 0 & stage3 == 5 
replace DGstage3 = II2_DG_USA if DGfirst == 1 & stage3 == 5

// Stage3 How fast do I contribute?
gen rt_DGstage3 = rt_I1_DG_Peru if DGfirst == 0 & stage3 == 2 
replace rt_DGstage3 = rt_II1_DG_Peru if DGfirst == 1 & stage3 == 2 
replace rt_DGstage3 = rt_I1_DG_Chile if DGfirst == 0  & stage3 == 1 
replace rt_DGstage3 = rt_II1_DG_Chile if DGfirst == 1 & stage3 == 1 
replace rt_DGstage3 = rt_I1_DG_Vene if DGfirst == 0  & stage3 == 4 
replace rt_DGstage3 = rt_II1_DG_Vene if DGfirst == 1 & stage3 == 4 
replace rt_DGstage3 = rt_I2_DG_USA if DGfirst == 0 & stage3 == 5 
replace rt_DGstage3 = rt_II2_DG_USA if DGfirst == 1 & stage3 == 5


// Stage4 WIEVIEL GEBE ICH?
gen DGstage4 = I1_DG_Peru if DGfirst == 0 & USA == 0 & stage4 == 2 
replace DGstage4 = II1_DG_Peru if DGfirst == 1 & USA == 0 & stage4 == 2 
replace DGstage4 = I2_DG_Peru if DGfirst == 0 & USA == 1 & stage4 == 2 
replace DGstage4 = II2_DG_Peru if DGfirst == 1 & USA == 1 & stage4 == 2 

replace DGstage4 = I1_DG_Chile if DGfirst == 0 & USA == 0 & stage4 == 1 
replace DGstage4 = II1_DG_Chile if DGfirst == 1 & USA == 0 & stage4 == 1 
replace DGstage4 = I2_DG_Chile if DGfirst == 0 & USA == 1 & stage4 == 1 
replace DGstage4 = II2_DG_Chile if DGfirst == 1 & USA == 1 & stage4 == 1 

replace DGstage4 = I1_DG_Vene if DGfirst == 0 & USA == 0 & stage4 == 4 
replace DGstage4 = II1_DG_Vene if DGfirst == 1 & USA == 0 & stage4 == 4 
replace DGstage4 = I2_DG_Vene if DGfirst == 0 & USA == 1 & stage4 == 4 
replace DGstage4 = II2_DG_Vene if DGfirst == 1 & USA == 1 & stage4 == 4

// Stage4 How fast du I allocate?
gen rt_DGstage4 = rt_I1_DG_Peru if DGfirst == 0 & USA == 0 & stage4 == 2 
replace rt_DGstage4 = rt_II1_DG_Peru if DGfirst == 1 & USA == 0 & stage4 == 2 
replace rt_DGstage4 = rt_I2_DG_Peru if DGfirst == 0 & USA == 1 & stage4 == 2 
replace rt_DGstage4 = rt_II2_DG_Peru if DGfirst == 1 & USA == 1 & stage4 == 2 

replace rt_DGstage4 = rt_I1_DG_Chile if DGfirst == 0 & USA == 0 & stage4 == 1 
replace rt_DGstage4 = rt_II1_DG_Chile if DGfirst == 1 & USA == 0 & stage4 == 1 
replace rt_DGstage4 = rt_I2_DG_Chile if DGfirst == 0 & USA == 1 & stage4 == 1 
replace rt_DGstage4 = rt_II2_DG_Chile if DGfirst == 1 & USA == 1 & stage4 == 1 

replace rt_DGstage4 = rt_I1_DG_Vene if DGfirst == 0 & USA == 0 & stage4 == 4 
replace rt_DGstage4 = rt_II1_DG_Vene if DGfirst == 1 & USA == 0 & stage4 == 4 
replace rt_DGstage4 = rt_I2_DG_Vene if DGfirst == 0 & USA == 1 & stage4 == 4 
replace rt_DGstage4 = rt_II2_DG_Vene if DGfirst == 1 & USA == 1 & stage4 == 4



* Gen Closeness
// Stage1 NAHE BIN ICH?
gen OSIOstage1 = I1_OSIO_Colom if DGfirst == 0 & USA == 0 & stage1 == 3 
replace OSIOstage1 = II1_OSIO_Colom if DGfirst == 1 & USA == 0 & stage1 == 3 
replace OSIOstage1 = I2_OSIO_Colom if DGfirst == 0 & USA == 1 & stage1 == 3 
replace OSIOstage1 = II2_OSIO_Colom if DGfirst == 1 & USA == 1 & stage1 == 3  

// Stage1 How fast do I respond?
gen rt_OSIOstage1 = rt_I1_OSIO_Colom if DGfirst == 0 & USA == 0 & stage1 == 3 
replace rt_OSIOstage1 = rt_II1_OSIO_Colom if DGfirst == 1 & USA == 0 & stage1 == 3 
replace rt_OSIOstage1 = rt_I2_OSIO_Colom if DGfirst == 0 & USA == 1 & stage1 == 3 
replace rt_OSIOstage1 = rt_II2_OSIO_Colom if DGfirst == 1 & USA == 1 & stage1 == 3  


// Stage2 NAHE BIN ICH?
gen OSIOstage2 = I1_OSIO_Peru if DGfirst == 0 & USA == 0 & stage2 == 2 
replace OSIOstage2 = II1_OSIO_Peru if DGfirst == 1 & USA == 0 & stage2 == 2 
replace OSIOstage2 = I2_OSIO_Peru if DGfirst == 0 & USA == 1 & stage2 == 2 
replace OSIOstage2 = II2_OSIO_Peru if DGfirst == 1 & USA == 1 & stage2 == 2 

replace OSIOstage2 = I1_OSIO_Chile if DGfirst == 0 & USA == 0 & stage2 == 1 
replace OSIOstage2 = II1_OSIO_Chile if DGfirst == 1 & USA == 0 & stage2 == 1 
replace OSIOstage2 = I2_OSIO_Chile if DGfirst == 0 & USA == 1 & stage2 == 1 
replace OSIOstage2 = II2_OSIO_Chile if DGfirst == 1 & USA == 1 & stage2 == 1 

replace OSIOstage2 = I1_OSIO_Vene if DGfirst == 0 & USA == 0 & stage2 == 4 
replace OSIOstage2 = II1_OSIO_Vene if DGfirst == 1 & USA == 0 & stage2 == 4 
replace OSIOstage2 = I2_OSIO_Vene if DGfirst == 0 & USA == 1 & stage2 == 4 
replace OSIOstage2 = II2_OSIO_Vene if DGfirst == 1 & USA == 1 & stage2 == 4

// Stage2 How fast do I respond?
gen rt_OSIOstage2 = rt_I1_OSIO_Peru if DGfirst == 0 & USA == 0 & stage2 == 2 
replace rt_OSIOstage2 = rt_II1_OSIO_Peru if DGfirst == 1 & USA == 0 & stage2 == 2 
replace rt_OSIOstage2 = rt_I2_OSIO_Peru if DGfirst == 0 & USA == 1 & stage2 == 2 
replace rt_OSIOstage2 = rt_II2_OSIO_Peru if DGfirst == 1 & USA == 1 & stage2 == 2 

replace rt_OSIOstage2 = rt_I1_OSIO_Chile if DGfirst == 0 & USA == 0 & stage2 == 1 
replace rt_OSIOstage2 = rt_II1_OSIO_Chile if DGfirst == 1 & USA == 0 & stage2 == 1 
replace rt_OSIOstage2 = rt_I2_OSIO_Chile if DGfirst == 0 & USA == 1 & stage2 == 1 
replace rt_OSIOstage2 = rt_II2_OSIO_Chile if DGfirst == 1 & USA == 1 & stage2 == 1 

replace rt_OSIOstage2 = rt_I1_OSIO_Vene if DGfirst == 0 & USA == 0 & stage2 == 4 
replace rt_OSIOstage2 = rt_II1_OSIO_Vene if DGfirst == 1 & USA == 0 & stage2 == 4 
replace rt_OSIOstage2 = rt_I2_OSIO_Vene if DGfirst == 0 & USA == 1 & stage2 == 4 
replace rt_OSIOstage2 = rt_II2_OSIO_Vene if DGfirst == 1 & USA == 1 & stage2 == 4

// Stage3 NAHE BIN ICH?
gen OSIOstage3 = I1_OSIO_Peru if DGfirst == 0 & stage3 == 2 
replace OSIOstage3 = II1_OSIO_Peru if DGfirst == 1 & stage3 == 2 
replace OSIOstage3 = I1_OSIO_Chile if DGfirst == 0  & stage3 == 1 
replace OSIOstage3 = II1_OSIO_Chile if DGfirst == 1 & stage3 == 1 
replace OSIOstage3 = I1_OSIO_Vene if DGfirst == 0  & stage3 == 4 
replace OSIOstage3 = II1_OSIO_Vene if DGfirst == 1 & stage3 == 4 
replace OSIOstage3 = I2_OSIO_USA if DGfirst == 0 & stage3 == 5 
replace OSIOstage3 = II2_OSIO_USA if DGfirst == 1 & stage3 == 5

// Stage3 How fast do I respond?
gen rt_OSIOstage3 = rt_I1_OSIO_Peru if DGfirst == 0 & stage3 == 2 
replace rt_OSIOstage3 = rt_II1_OSIO_Peru if DGfirst == 1 & stage3 == 2 
replace rt_OSIOstage3 = rt_I1_OSIO_Chile if DGfirst == 0  & stage3 == 1 
replace rt_OSIOstage3 = rt_II1_OSIO_Chile if DGfirst == 1 & stage3 == 1 
replace rt_OSIOstage3 = rt_I1_OSIO_Vene if DGfirst == 0  & stage3 == 4 
replace rt_OSIOstage3 = rt_II1_OSIO_Vene if DGfirst == 1 & stage3 == 4 
replace rt_OSIOstage3 = rt_I2_OSIO_USA if DGfirst == 0 & stage3 == 5 
replace rt_OSIOstage3 = rt_II2_OSIO_USA if DGfirst == 1 & stage3 == 5

// Stage4 NAHE BIN ICH?
gen OSIOstage4 = I1_OSIO_Peru if DGfirst == 0 & USA == 0 & stage4 == 2 
replace OSIOstage4 = II1_OSIO_Peru if DGfirst == 1 & USA == 0 & stage4 == 2 
replace OSIOstage4 = I2_OSIO_Peru if DGfirst == 0 & USA == 1 & stage4 == 2 
replace OSIOstage4 = II2_OSIO_Peru if DGfirst == 1 & USA == 1 & stage4 == 2 

replace OSIOstage4 = I1_OSIO_Chile if DGfirst == 0 & USA == 0 & stage4 == 1 
replace OSIOstage4 = II1_OSIO_Chile if DGfirst == 1 & USA == 0 & stage4 == 1 
replace OSIOstage4 = I2_OSIO_Chile if DGfirst == 0 & USA == 1 & stage4 == 1 
replace OSIOstage4 = II2_OSIO_Chile if DGfirst == 1 & USA == 1 & stage4 == 1 

replace OSIOstage4 = I1_OSIO_Vene if DGfirst == 0 & USA == 0 & stage4 == 4 
replace OSIOstage4 = II1_OSIO_Vene if DGfirst == 1 & USA == 0 & stage4 == 4 
replace OSIOstage4 = I2_OSIO_Vene if DGfirst == 0 & USA == 1 & stage4 == 4 
replace OSIOstage4 = II2_OSIO_Vene if DGfirst == 1 & USA == 1 & stage4 == 4

// Stage4 How fast do I respond?
gen rt_OSIOstage4 = rt_I1_OSIO_Peru if DGfirst == 0 & USA == 0 & stage4 == 2 
replace rt_OSIOstage4 = rt_II1_OSIO_Peru if DGfirst == 1 & USA == 0 & stage4 == 2 
replace rt_OSIOstage4 = rt_I2_OSIO_Peru if DGfirst == 0 & USA == 1 & stage4 == 2 
replace rt_OSIOstage4 = rt_II2_OSIO_Peru if DGfirst == 1 & USA == 1 & stage4 == 2 

replace rt_OSIOstage4 = rt_I1_OSIO_Chile if DGfirst == 0 & USA == 0 & stage4 == 1 
replace rt_OSIOstage4 = rt_II1_OSIO_Chile if DGfirst == 1 & USA == 0 & stage4 == 1 
replace rt_OSIOstage4 = rt_I2_OSIO_Chile if DGfirst == 0 & USA == 1 & stage4 == 1 
replace rt_OSIOstage4 = rt_II2_OSIO_Chile if DGfirst == 1 & USA == 1 & stage4 == 1 

replace rt_OSIOstage4 = rt_I1_OSIO_Vene if DGfirst == 0 & USA == 0 & stage4 == 4 
replace rt_OSIOstage4 = rt_II1_OSIO_Vene if DGfirst == 1 & USA == 0 & stage4 == 4 
replace rt_OSIOstage4 = rt_I2_OSIO_Vene if DGfirst == 0 & USA == 1 & stage4 == 4 
replace rt_OSIOstage4 = rt_II2_OSIO_Vene if DGfirst == 1 & USA == 1 & stage4 == 4



save "$Data_path\colombia.dta", replace

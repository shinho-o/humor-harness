# 사진 세트 설명

사진 파일은 이 저장소에 넣지 않았다. 대부분 저작권이 사진가나 원 게시자에게 있고, 자유 이용 사진도 다시 배포할 때 생기는 혼선을 줄이기 위해서다. 아래는 어떤 사진을 어디서 몇 장 썼는지에 대한 기록이다. 다시 돌릴 때는 자기 사진(또는 `inputs/example_posts.json` 같은 장면 설명)을 쓰면 된다.

## 세트별 요약

| 세트 | 장수 | 출처 종류 | 이용 조건 | 이 저장소에서 쓰는 곳 |
|---|---|---|---|---|
| 1차 (`fr_`) | 60 | 코미디 야생동물 사진 공모전(Comedy Wildlife Photography Awards) 2024~2026 본선작 공개 갤러리. 134장을 받아 60장을 골랐다 | 저작권은 사진가에게 있다. 수업 연구 목적으로만 썼고 원제는 화면에 보여 주지 않았다 | `data/outputs/set1/` (P·Q·R·T·M·W·V는 `pool_7conditions.json`, K·J·J2·J3는 `*_pick.json`) |
| 2차 (`data/photo_set2.json`의 `selected40`) | 40 | 한국 커뮤니티 제목학원 게시물 사진 30장(`lk_` 16, `lk2_` 14), 위키미디어 공용 검색 사진 5장(`in_`), 플리커 자유 이용 사진 5장(해시 id) | 커뮤니티 사진은 저작권 불명이라 공개하지 않는다. 플리커 5장은 CC0 4장, 퍼블릭 도메인 표시 1장 | `data/outputs/set2/` (P·K·J·J2·J3) |
| 사진 풀 (`images/pool`) | 307 | 위키미디어 공용 236, 플리커 67, 기타 4. 영어 검색어(예: cat in box, pug)로 자동 수집 | 위키미디어 236장은 CC0 94장, 퍼블릭 도메인 142장 | 2차 세트 후보, 아래 목록 |
| 3차 후보 | 165 | 위키미디어 공용 CC0·퍼블릭 도메인 새 수집분(검색어 35개). 요청 제한(429)에 몇 번 걸려 정해 둔 원칙대로 수집을 멈췄다 | CC0·퍼블릭 도메인 | 쓰지 않았다 (1차 거르기까지만) |

그 밖에 앞선 제목학원 심사 페이지에서는 커뮤니티에서 잘 알려진 짤 사진과 무료 사진을 썼다. 이 사진들의 원래 제목(사람이 쓴 것)은 공개하지 않는다.

## 고른 기준

- 사람 얼굴이 알아보이는 사진, 종교 이미지는 뺐다.
- 2차 세트는 분리된 AI 세션이 "제목이 있어야 완성되는 사진인가", "사진만으로 웃긴가", "귀여운가", "뺄 이유가 있나"를 점수로 매긴 뒤(거르기용, 정답 아님), 귀엽거나 뺄 이유가 있는 사진을 빼고 상위 70장을 연구자가 직접 보며 18장을 빼고 남은 순서대로 40장을 썼다. 목록과 뺀 18장의 id는 `data/photo_set2.json`, 잠금은 `data/plan/photo_set2.lock`.

## 위키미디어 공용 사진 목록 (사진 풀, CC0·퍼블릭 도메인)

원본은 아래 주소에서 직접 받을 수 있다. 저작자 표시 의무가 없는 사진이지만, 다시 쓸 때는 주소를 함께 적어 두기를 권한다.

| id | 이용 조건 | 수집 검색어 | 원본 페이지 |
|---|---|---|---|
| e9e5b3bc | CC0 | empty classroom | https://commons.wikimedia.org/w/index.php?curid=134278127 |
| 06277659 | CC0 | empty classroom | https://commons.wikimedia.org/w/index.php?curid=142991691 |
| e39950b7 | CC0 | toy figure | https://commons.wikimedia.org/w/index.php?curid=82208773 |
| bec1514c | CC0 | lonely chair | https://commons.wikimedia.org/w/index.php?curid=140024333 |
| wm30626951 | CC0 | cat yawning | https://commons.wikimedia.org/wiki/File:A_cat_yawn_on_a_%27Motorcycle%27..JPG |
| wm88814464 | CC0 | cat yawning | https://commons.wikimedia.org/wiki/File:Ava_Yawning.jpg |
| wm10074960 | 퍼블릭 도메인 | cat yawning | https://commons.wikimedia.org/wiki/File:Calico_Yawn.jpg |
| wm5028653 | 퍼블릭 도메인 | dog tongue out | https://commons.wikimedia.org/wiki/File:Bosco,_Poodle_Terrier_mix.JPG |
| wm12069156 | CC0 | dog tongue out | https://commons.wikimedia.org/wiki/File:Boxer_(dog)_In_Iran,_Mostafa_Meraji_Canon_Photography_Free_Photo.jpg |
| wm3499072 | 퍼블릭 도메인 | dog tongue out | https://commons.wikimedia.org/wiki/File:Boxer_dog_Chloe-300.jpg |
| wm69208865 | 퍼블릭 도메인 | frog sitting | https://commons.wikimedia.org/wiki/File:Berry_cute_tree_frog!_(15116753196).jpg |
| wm16147088 | 퍼블릭 도메인 | frog sitting | https://commons.wikimedia.org/wiki/File:California_tree_frog_(Pseudacris_cadaverina)_(51946474846).jpg |
| wm16147082 | 퍼블릭 도메인 | frog sitting | https://commons.wikimedia.org/wiki/File:California_tree_frog_(Pseudacris_cadaverina)_(51947080035).jpg |
| wm19065958 | 퍼블릭 도메인 | seal resting | https://commons.wikimedia.org/wiki/File:Coat_of_Arms_and_Seal_of_Virginia_(side-by-side).png |
| wm10127447 | 퍼블릭 도메인 | seal resting | https://commons.wikimedia.org/wiki/File:Elephant_Island_by_Landsat_8.jpeg |
| wm16983474 | CC0 | seal resting | https://commons.wikimedia.org/wiki/File:Elephant_seals_resting_21_00_02_841000.jpeg |
| wm94252872 | 퍼블릭 도메인 | goat portrait | https://commons.wikimedia.org/wiki/File:A_Young_Boy_with_a_Billy_Goat_by_Anthonie_Palamedesz.jpg |
| wm77748327 | 퍼블릭 도메인 | goat portrait | https://commons.wikimedia.org/wiki/File:Anonymous_-_Portrait_of_a_Ladakhi_Mountain_Goat_-_1919.944_-_Art_Institute_of_Chicago.jpg |
| wm98858688 | CC0 | goat portrait | https://commons.wikimedia.org/wiki/File:Brown-goat-award.jpg |
| wm61646966 | CC0 | penguin walking | https://commons.wikimedia.org/wiki/File:Blue_iceberg_with_penguins_(Unsplash).jpg |
| wm19587025 | CC0 | penguin walking | https://commons.wikimedia.org/wiki/File:Boulders_Beach_-_BouldersBeach4291.jpg |
| wm17985409 | 퍼블릭 도메인 | penguin walking | https://commons.wikimedia.org/wiki/File:Corp2458_-_Flickr_-_NOAA_Photo_Library.jpg |
| wm99304422 | CC0 | duckling | https://commons.wikimedia.org/wiki/File:2428Domesticated_ducklings_in_Bulacan_19.jpg |
| wm99304428 | CC0 | duckling | https://commons.wikimedia.org/wiki/File:2428Domesticated_ducklings_in_Bulacan_22.jpg |
| wm99304431 | CC0 | duckling | https://commons.wikimedia.org/wiki/File:2428Domesticated_ducklings_in_Bulacan_23.jpg |
| wm85490557 | CC0 | hamster eating | https://commons.wikimedia.org/wiki/File:Dutch_skate_cocoa._Erven_Caspar_Flick_(titel_op_object),_RP-P-1912-2469.jpg |
| wm14469241 | CC0 | hamster eating | https://commons.wikimedia.org/wiki/File:Hamster_and_her_Ice_cream.jpg |
| wm15690260 | CC0 | hamster eating | https://commons.wikimedia.org/wiki/File:Pet_Hamster_eating_cucumber.JPG |
| wm16326652 | 퍼블릭 도메인 | owl staring | https://commons.wikimedia.org/wiki/File:Carrie,_-ScienceWoman_(16740400769).jpg |
| wm17017725 | 퍼블릭 도메인 | owl staring | https://commons.wikimedia.org/wiki/File:Great_horned_owl!_(54608768597).jpg |
| wm17017726 | 퍼블릭 도메인 | owl staring | https://commons.wikimedia.org/wiki/File:Great_horned_owl!_(54609842854).jpg |
| wm37424558 | 퍼블릭 도메인 | pigeon city | https://commons.wikimedia.org/wiki/File:Columba_livia_1873.jpg |
| wm60440949 | 퍼블릭 도메인 | pigeon city | https://commons.wikimedia.org/wiki/File:Columba_livia_90.jpg |
| wm10981744 | 퍼블릭 도메인 | pigeon city | https://commons.wikimedia.org/wiki/File:Columba_livia_by_Naumann.jpg |
| wm15651825 | 퍼블릭 도메인 | snowman | https://commons.wikimedia.org/wiki/File:Bonne_Annee_snowman_postcard.jpg |
| wm15651905 | 퍼블릭 도메인 | snowman | https://commons.wikimedia.org/wiki/File:Child_and_melting_snowman,_1916.jpg |
| wm5849220 | 퍼블릭 도메인 | snowman | https://commons.wikimedia.org/wiki/File:Churchill_Snowman.jpg |
| wm14767756 | CC0 | vending machine | https://commons.wikimedia.org/wiki/File:Corrected_Vending_Machine_Engrish_at_NTU_CLD.jpg |
| wm13553835 | CC0 | vending machine | https://commons.wikimedia.org/wiki/File:E-ZPass_vending_machine.jpg |
| wm16801319 | 퍼블릭 도메인 | vending machine | https://commons.wikimedia.org/wiki/File:Girl_putting_penny_into_vending_machine,_San_Antonio,_Texas.jpg |
| wm31451873 | CC0 | broken umbrella | https://commons.wikimedia.org/wiki/File:Filling_an_umbrella_with_mud_-_The_Tricks_of_Naughty_Boys_(1900),_page_6b_-_BL.jpg |
| wm14777925 | 퍼블릭 도메인 | broken umbrella | https://commons.wikimedia.org/wiki/File:JBN001458_-_Elei%C3%A7%C3%B5es_em_Lisboa,_o_povo_aguarda_a_abertura_das_urnas_na_Igreja_dos_Anjos.jpg |
| wm6452860 | 퍼블릭 도메인 | broken umbrella | https://commons.wikimedia.org/wiki/File:Nixon_and_Paine_at_Apollo_12_Launch_-_GPN-2000-001668.jpg |
| wm17038988 | CC0 | traffic cone | https://commons.wikimedia.org/wiki/File:A_composite_image_of_traffic_cones_-_yellow,_blue_and_green.jpg |
| wm34573 | 퍼블릭 도메인 | traffic cone | https://commons.wikimedia.org/wiki/File:Cones.jpg |
| wm12531324 | CC0 | traffic cone | https://commons.wikimedia.org/wiki/File:Duke_of_Wellington_statue_with_a_traffic_cone_hat.jpg |
| wm14290158 | CC0 | pareidolia | https://commons.wikimedia.org/wiki/File:Fasciated_smiley-face_zinnia.png |
| wm11506770 | 퍼블릭 도메인 | pareidolia | https://commons.wikimedia.org/wiki/File:Geastrum_welwitschii.jpg |
| wm22174760 | 퍼블릭 도메인 | pareidolia | https://commons.wikimedia.org/wiki/File:Giuseppe_Arcimboldo_-_Four_Seasons_in_One_Head_-_Google_Art_Project.jpg |
| wm15331018 | CC0 | empty bench | https://commons.wikimedia.org/wiki/File:Bench,_Baratashvili_street,_Tbilisi,_Georgia.jpg |
| wm16168264 | CC0 | empty bench | https://commons.wikimedia.org/wiki/File:Bench_Moulin-Haut.jpg |
| wm24921665 | 퍼블릭 도메인 | empty bench | https://commons.wikimedia.org/wiki/File:Bench_by_the_road.jpg |
| wm20152140 | CC0 | shopping cart | https://commons.wikimedia.org/wiki/File:2026-09-26_Scan%26Go_smart_trolley_at_Woolworths_store.jpg |
| wm17760216 | CC0 | shopping cart | https://commons.wikimedia.org/wiki/File:Abandoned_shopping_cart.jpg |
| wm15810513 | 퍼블릭 도메인 | shopping cart | https://commons.wikimedia.org/wiki/File:DM_drogerie_markt._%C5%81%C3%B3d%C5%BA,_Politechniki_Avenue_1._Shopping_cart_with_a_magnifying_glass.jpg |
| wm13531638 | CC0 | alpaca | https://commons.wikimedia.org/wiki/File:Alpaca_2_-_Indiana_State_Fair.jpg |
| wm17937887 | CC0 | alpaca | https://commons.wikimedia.org/wiki/File:Alpaca_del_sitio_Arqueol%C3%B3gico.jpg |
| wm11455416 | 퍼블릭 도메인 | alpaca | https://commons.wikimedia.org/wiki/File:Alpaca_in_the_Zoo_of_Yuzhno-Sakhalinsk_1.JPG |
| wm20188522 | CC0 | capybara | https://commons.wikimedia.org/wiki/File:Alone_Capybara_in_Surabaya_Zoo.jpg |
| wm520468 | 퍼블릭 도메인 | capybara | https://commons.wikimedia.org/wiki/File:Bristol.zoo.capybara.arp.jpg |
| wm20188522 | CC0 | capybara | https://commons.wikimedia.org/wiki/File:Capybara_Family_Sits_in_Surabaya_Zoo.jpg |
| wm47153921 | 퍼블릭 도메인 | raccoon | https://commons.wikimedia.org/wiki/File:Baby_Bandits_(15086307402).jpg |
| wm11813258 | 퍼블릭 도메인 | raccoon | https://commons.wikimedia.org/wiki/File:Brightening_City_Walks_(51975306130).jpg |
| wm19226407 | CC0 | raccoon | https://commons.wikimedia.org/wiki/File:Common_Raccoon_565712207.jpg |
| wm12259312 | 퍼블릭 도메인 | cat surprised | https://commons.wikimedia.org/wiki/File:(Narbonne)_Baigneuse_surprise_-_Alexandre_Falgui%C3%A8re_-_Mus%C3%A9e_des_Beaux-Arts_de_Narbonne.jpg |
| wm13858369 | 퍼블릭 도메인 | cat surprised | https://commons.wikimedia.org/wiki/File:(Venice)_The_Surprise_by_Antonio_Canova_in_Correr_Museum.jpg |
| wm2222324 | 퍼블릭 도메인 | cat surprised | https://commons.wikimedia.org/wiki/File:A_Scene_from_Troilus_and_Cressida_-_Angelica_Kauffmann.jpg |
| wm87853790 | 퍼블릭 도메인 | cat surprised | https://commons.wikimedia.org/wiki/File:Anders_Zorn_Surprised_Thielska_465.tif |
| wm12445655 | 퍼블릭 도메인 | cat surprised | https://commons.wikimedia.org/wiki/File:Boucher_Surprise_Woman_and_Cat.jpg |
| wm14683930 | 퍼블릭 도메인 | cat in box | https://commons.wikimedia.org/wiki/File:1635_Blaeu_Map_Guiana,_Venezuela,_and_El_Dorado_-_Geographicus_-_Guiana-blaeu-1635.jpg |
| wm14675729 | 퍼블릭 도메인 | cat in box | https://commons.wikimedia.org/wiki/File:1794_Boulton_and_Anville_Wall_Map_of_Africa_(most_important_18th_cntry_map_of_Africa)_-_Geographicus_-_Africa2-boulton-1794.jpg |
| wm117971 | 퍼블릭 도메인 | cat in box | https://commons.wikimedia.org/wiki/File:Australian_infantry_small_box_respirators_Ypres_1917.jpg |
| wm60915614 | CC0 | cat in box | https://commons.wikimedia.org/wiki/File:Box_for_animal_mummy_surmounted_by_a_cat,_inscribed_MET_LC-12.182.27_EGDP023747.jpg |
| wm60915750 | CC0 | cat in box | https://commons.wikimedia.org/wiki/File:Box_for_animal_mummy_surmounted_by_a_cat,_inscribed_MET_LC-12_182_27_EGDP023742.jpg |
| wm40269865 | CC0 | cat sink | https://commons.wikimedia.org/wiki/File:Bdg_Ratusz_zn2_5-2015.jpg |
| wm12601659 | 퍼블릭 도메인 | cat sink | https://commons.wikimedia.org/wiki/File:Bicolor_tuxedo_cat.jpg |
| wm16400296 | 퍼블릭 도메인 | cat sink | https://commons.wikimedia.org/wiki/File:Carson_Sink_1908_1-250,000_-_PCL_Map_Collection_-_txu-pclmaps-topo-nv-carson_sink-1908.jpg |
| wm4936825 | 퍼블릭 도메인 | cat sink | https://commons.wikimedia.org/wiki/File:Cat_drinking_water.JPG |
| wm60884540 | CC0 | cat sink | https://commons.wikimedia.org/wiki/File:Design_for_a_Sink_and_Vanity_MET_DP812375.jpg |
| wm83693962 | CC0 | dog car window | https://commons.wikimedia.org/wiki/File:Blick_von_Schaftreppe_Pirna_nach_Dresden_aif_Innenstadt_2018.jpg |
| wm61855629 | CC0 | dog car window | https://commons.wikimedia.org/wiki/File:Dog_in_car_(Unsplash).jpg |
| wm12940402 | 퍼블릭 도메인 | dog car window | https://commons.wikimedia.org/wiki/File:Drawing_of_President_Barack_Obama_and_Bo_-_DPLA_-_ceaaa1885cf1ff1a54eaf026cd8cd659.jpg |
| wm23419337 | 퍼블릭 도메인 | dog car window | https://commons.wikimedia.org/wiki/File:Ford_B0981_NLGRF_photo_contact_sheet_(1976-08-06)(Gerald_Ford_Library).jpg |
| wm23420981 | 퍼블릭 도메인 | dog car window | https://commons.wikimedia.org/wiki/File:Ford_B1281_NLGRF_photo_contact_sheet_(1976-08-19)(Gerald_Ford_Library).jpg |
| wm14763827 | 퍼블릭 도메인 | pug | https://commons.wikimedia.org/wiki/File:1910_circa_Emil_Uhlmann_Sammelbild-Serie_5351_Bild_5_Foxterrier_Zwergspitz_Neufoundlaender_Mops_Rattler,_Bildseite_01.jpg |
| wm5191522 | 퍼블릭 도메인 | pug | https://commons.wikimedia.org/wiki/File:Betsy_the_pug_11122008.jpg |
| wm10712193 | 퍼블릭 도메인 | pug | https://commons.wikimedia.org/wiki/File:Die_Gartenlaube_(1885)_b_319_2.jpg |
| wm26559438 | 퍼블릭 도메인 | pug | https://commons.wikimedia.org/wiki/File:Henry_Bernard_Chalon_-_A_favourite_Pug_bitch_(1802).jpg |
| wm13217314 | 퍼블릭 도메인 | pug | https://commons.wikimedia.org/wiki/File:Karl_Reichert_Ein_Mops_mit_japanischer_Puppe_1898.jpg |
| wm17373427 | CC0 | corgi | https://commons.wikimedia.org/wiki/File:8_week_old_corgi_girl.jpg |
| wm16927227 | 퍼블릭 도메인 | corgi | https://commons.wikimedia.org/wiki/File:California_-_Pacific_Grove_-_NARA_-_543500.jpg |
| wm18009194 | CC0 | corgi | https://commons.wikimedia.org/wiki/File:Corgi-Siberian_Husky_Profile.jpg |
| wm28182449 | CC0 | corgi | https://commons.wikimedia.org/wiki/File:Corgi_Toys_-_Massey_Ferguson_165.jpg |
| wm15173016 | CC0 | corgi | https://commons.wikimedia.org/wiki/File:Corgi_Welbike_(1942).jpg |
| wm17969922 | CC0 | puppies sleeping | https://commons.wikimedia.org/wiki/File:10_Week_Old_German_Shorthaired_Pointer_Puppy_Sleeping_On_Sofa.jpg |
| wm17597234 | CC0 | puppies sleeping | https://commons.wikimedia.org/wiki/File:A_spoiled_dog_tucked_in_bed.jpg |
| wm18757388 | CC0 | puppies sleeping | https://commons.wikimedia.org/wiki/File:Airedale_Puppies.jpg |
| wm76003097 | CC0 | puppies sleeping | https://commons.wikimedia.org/wiki/File:Clevelandart_1966.451.jpg |
| wm6082717 | 퍼블릭 도메인 | puppies sleeping | https://commons.wikimedia.org/wiki/File:JapaneseSpitz%26PoodlePuppySleeping.jpg |
| wm50178140 | 퍼블릭 도메인 | goat on roof | https://commons.wikimedia.org/wiki/File:Bridge_to_Goat_Island_(NYPL_b11707614-G90F413_017B).tiff |
| wm50178139 | 퍼블릭 도메인 | goat on roof | https://commons.wikimedia.org/wiki/File:Bridge_to_Goat_Island_(NYPL_b11707614-G90F413_017F).tiff |
| wm50178167 | 퍼블릭 도메인 | goat on roof | https://commons.wikimedia.org/wiki/File:Bridge_to_Goat_Island_(NYPL_b11707614-G90F413_021B).tiff |
| wm50178166 | 퍼블릭 도메인 | goat on roof | https://commons.wikimedia.org/wiki/File:Bridge_to_Goat_Island_(NYPL_b11707614-G90F413_021F).tiff |
| wm50178194 | 퍼블릭 도메인 | goat on roof | https://commons.wikimedia.org/wiki/File:Bridge_to_Goat_Island_(NYPL_b11707614-G90F413_022B).tiff |
| wm15972020 | CC0 | sheep staring | https://commons.wikimedia.org/wiki/File:Cao_de_Pastoreio_Observando_Ovelhas.jpg |
| wm43508037 | 퍼블릭 도메인 | sheep staring | https://commons.wikimedia.org/wiki/File:Irish_fairy_tales_(1920)_(14801974193).jpg |
| wm18651439 | 퍼블릭 도메인 | cow close-up | https://commons.wikimedia.org/wiki/File:20110419-RD-LSC-0910_-_REAP_Grant_-_Cow_Powered_Farm.jpg |
| wm34248392 | 퍼블릭 도메인 | cow close-up | https://commons.wikimedia.org/wiki/File:AERIAL_VIEW_OF_SHED,_CLOSE-UP_OF_NORTH_AND_EAST_ENDS_-_Grant-Kohrs_Ranch,_Cow_Shed,_Highway_10,_Deer_Lodge,_Powell_County,_MT_HABS_MONT,39-DELO,1-L-2.tif |
| wm16899360 | 퍼블릭 도메인 | cow close-up | https://commons.wikimedia.org/wiki/File:A_close-up_of_Gaines_McGlothin,_R._F._D._2,_Kingsport,_Tennessee,_with_his_two_mules._McGlothin_has_two_cows_and..._-_NARA_-_532746.jpg |
| wm16117528 | 퍼블릭 도메인 | cow close-up | https://commons.wikimedia.org/wiki/File:A_close-up_of_Gaines_McGlothin,_R._F._D._2,_Kingsport,_Tennessee,_with_his_two_mules._McGlothin_has_two_cows_and..._-_NARA_-_532746.tif |
| wm10066323 | 퍼블릭 도메인 | cow close-up | https://commons.wikimedia.org/wiki/File:Brown_bear_cow_with_cubs,_USFWS_05373.jpg |
| wm11526789 | 퍼블릭 도메인 | horse teeth | https://commons.wikimedia.org/wiki/File:Horse_Teeth_-_Fig_1_-_The_Foal._p116_._Brett%27s_Colonists%27_Guide_1883.tif |
| wm11526789 | 퍼블릭 도메인 | horse teeth | https://commons.wikimedia.org/wiki/File:Horse_Teeth_-_Fig_2_-_Yearling_._p116_._Brett%27s_Colonists%27_Guide_1883.tif |
| wm11526789 | 퍼블릭 도메인 | horse teeth | https://commons.wikimedia.org/wiki/File:Horse_Teeth_-_Fig_3_-_Two_years._p116_._Brett%27s_Colonists%27_Guide_1883.tif_(2).tif |
| wm11526789 | 퍼블릭 도메인 | horse teeth | https://commons.wikimedia.org/wiki/File:Horse_Teeth_-_Fig_4_-_Three_years._p117_._Brett%27s_Colonists%27_Guide_1883.tif_(2).tif |
| wm11526789 | 퍼블릭 도메인 | horse teeth | https://commons.wikimedia.org/wiki/File:Horse_Teeth_-_Fig_5_-_Five_years._p117_._Brett%27s_Colonists%27_Guide_1883.tif_(2).tif |
| wm68640664 | 퍼블릭 도메인 | camel face | https://commons.wikimedia.org/wiki/File:1929_(septembre),_d%C3%A9faite_du_T.OE.C._%C3%A0_Carcassonne_face_aux_%27Canaris%27_(malgr%C3%A9_ce_saut_r%C3%A9ussi_de_Muratet_et_de_l%27un_des_fr%C3%A8res_Camel_%C3%A0_sa_droite);_%C3%A0_droite_le_demi_de_m%C3%AAl%C3%A9e_C%C3%A9cilia.jpg |
| wm7377012 | 퍼블릭 도메인 | camel face | https://commons.wikimedia.org/wiki/File:5_%D0%BB%D0%B8%D0%B2%D0%B8%D0%B9%D1%81%D0%BA%D0%B8%D1%85_%D0%B4%D0%B8%D0%BD%D0%B0%D1%80.JPG |
| wm15985695 | CC0 | camel face | https://commons.wikimedia.org/wiki/File:Banknote_from_Libya.jpg |
| wm842878 | 퍼블릭 도메인 | camel face | https://commons.wikimedia.org/wiki/File:Camel_face.jpg |
| wm65688495 | CC0 | camel face | https://commons.wikimedia.org/wiki/File:Camel_face_close-up_(39117085331).jpg |
| wm97382044 | CC0 | llama | https://commons.wikimedia.org/wiki/File:Cabeza_de_llama.jpg |
| wm43163702 | 퍼블릭 도메인 | llama | https://commons.wikimedia.org/wiki/File:Johnson%27s_household_book_of_nature_(Plate_XXXIX)_(7268668802).jpg |
| wm85591894 | CC0 | llama | https://commons.wikimedia.org/wiki/File:Lama_(Lama_glama)_Allocamelus._Lama_(titel_op_object),_RP-T-BR-2017-1-2-33.jpg |
| wm23611856 | 퍼블릭 도메인 | llama | https://commons.wikimedia.org/wiki/File:Lama_glama_Vicugna_pacos_range.png |
| wm16380459 | CC0 | llama | https://commons.wikimedia.org/wiki/File:Lama_glama_craneo.jpg |
| wm12651098 | CC0 | squirrel eating | https://commons.wikimedia.org/wiki/File:American_red_squirrel_eating_on_the_Universit%C3%A9_Laval_campus.jpg |
| wm16272968 | 퍼블릭 도메인 | squirrel eating | https://commons.wikimedia.org/wiki/File:Eastern_gray_squirrel_eating_maple_seeds_(52514725054).jpg |
| wm16272970 | 퍼블릭 도메인 | squirrel eating | https://commons.wikimedia.org/wiki/File:Eastern_gray_squirrel_eating_maple_seeds_in_a_tree_(52514449581).jpg |
| wm12541591 | CC0 | squirrel eating | https://commons.wikimedia.org/wiki/File:Eastern_grey_squirrel_eating,_Universit%C3%A9_Laval,_Quebec_City_02.jpg |
| wm19231665 | CC0 | squirrel eating | https://commons.wikimedia.org/wiki/File:Fox_squirrel_eating_orange.jpg |
| wm42719079 | 퍼블릭 도메인 | otter | https://commons.wikimedia.org/wiki/File:Ehemaliges_Kanonenboot_OTTER_um_1900.jpg |
| wm4260880 | 퍼블릭 도메인 | otter | https://commons.wikimedia.org/wiki/File:Lutra_lutra_(Common_otter)_fur_skins.jpg |
| wm2787053 | 퍼블릭 도메인 | otter | https://commons.wikimedia.org/wiki/File:Lutra_lutra_1_-_Otter,_Owl,_and_Wildlife_Park.jpg |
| wm2787057 | 퍼블릭 도메인 | otter | https://commons.wikimedia.org/wiki/File:Lutra_lutra_2_-_Otter,_Owl,_and_Wildlife_Park.jpg |
| wm3977578 | 퍼블릭 도메인 | otter | https://commons.wikimedia.org/wiki/File:Lutra_lutra_at_Skansen_spring_2008-2.JPG |
| wm85144231 | CC0 | seagull | https://commons.wikimedia.org/wiki/File:Black-headed_Gull_(Chroicocephalus_ridibundus).jpg |
| wm84964793 | 퍼블릭 도메인 | seagull | https://commons.wikimedia.org/wiki/File:Curtiss_SOC-3A_Seagull_landing_aboard_USS_Long_Island_(AVG-1)_on_17_June_1942_(80-G-14257).jpg |
| wm84964804 | 퍼블릭 도메인 | seagull | https://commons.wikimedia.org/wiki/File:Curtiss_SOC-3A_Seagull_of_VGS-1_is_launched_from_USS_Long_Island_(AVG-1)_on_21_May_1942_(80-G-14549).jpg |
| wm4173125 | 퍼블릭 도메인 | seagull | https://commons.wikimedia.org/wiki/File:Curtiss_SOC-3A_Seagull_of_VGS-1_landing_aboard_USS_Long_Island_(AVG-1),_20_April_1942_(80-G-14256).jpg |
| wm4173198 | 퍼블릭 도메인 | seagull | https://commons.wikimedia.org/wiki/File:Curtiss_SOC-3A_Seagulls_of_VGS-1_are_parked_on_the_flight_deck_of_USS_Long_Island_(AVG-1)_on_10_May_1942_(80-G-14521).jpg |
| wm5522895 | 퍼블릭 도메인 | crow | https://commons.wikimedia.org/wiki/File:Crow_1_(PSF).png |
| wm5522896 | 퍼블릭 도메인 | crow | https://commons.wikimedia.org/wiki/File:Crow_2_(PSF).png |
| wm12971575 | 퍼블릭 도메인 | crow | https://commons.wikimedia.org/wiki/File:Crow_Warrior_and_Counsellor.jpg |
| wm16263646 | CC0 | crow | https://commons.wikimedia.org/wiki/File:Crow_bird_and_beach_04.jpg |
| wm16263648 | CC0 | crow | https://commons.wikimedia.org/wiki/File:Crow_bird_and_beach_09.jpg |
| wm1998002 | 퍼블릭 도메인 | ducks walking | https://commons.wikimedia.org/wiki/File:Australian_Wood_Ducks_in_Kings_Park.jpg |
| wm16024123 | 퍼블릭 도메인 | ducks walking | https://commons.wikimedia.org/wiki/File:Avocets_walking_the_shoreline_(53657709162).jpg |
| wm16024505 | 퍼블릭 도메인 | ducks walking | https://commons.wikimedia.org/wiki/File:Flying_ducks_along_the_Beaver_River_(53640944576).jpg |
| wm90197563 | 퍼블릭 도메인 | ducks walking | https://commons.wikimedia.org/wiki/File:La_promenade_(BM_1856,0712.578).jpg |
| wm90146045 | 퍼블릭 도메인 | ducks walking | https://commons.wikimedia.org/wiki/File:La_promenade_(BM_1942,0310.1).jpg |
| wm17466239 | CC0 | chicken running | https://commons.wikimedia.org/wiki/File:Amulet_depicting_the_god_Amun,_faience_-_Museo_Egizio,_Turin_C_100_p01.jpg |
| wm17466241 | CC0 | chicken running | https://commons.wikimedia.org/wiki/File:Amulet_depicting_the_god_Amun,_faience_-_Museo_Egizio,_Turin_C_100_p02.jpg |
| wm17466245 | CC0 | chicken running | https://commons.wikimedia.org/wiki/File:Amulet_depicting_the_god_Amun,_faience_-_Museo_Egizio,_Turin_C_100_p04.jpg |
| wm586466 | 퍼블릭 도메인 | chicken running | https://commons.wikimedia.org/wiki/File:Bok_globules_in_IC2944.jpg |
| wm13649275 | 퍼블릭 도메인 | chicken running | https://commons.wikimedia.org/wiki/File:Brasil_c_100_(21931982060).jpg |
| wm17882248 | CC0 | macaque | https://commons.wikimedia.org/wiki/File:Bonnet_Macaque_David_raju-.jpg |
| wm16135582 | CC0 | macaque | https://commons.wikimedia.org/wiki/File:Bonnet_macaque_aralam-1.jpg |
| wm16135582 | CC0 | macaque | https://commons.wikimedia.org/wiki/File:Bonnet_macaque_aralam.jpg |
| wm18524763 | CC0 | macaque | https://commons.wikimedia.org/wiki/File:Bukit_Pelanduk-Sg_Pelek_Ferry_4.jpg |
| wm18028982 | CC0 | macaque | https://commons.wikimedia.org/wiki/File:Japanese_macaque_Macaca_fuscata.jpg |
| wm16381961 | 퍼블릭 도메인 | fox in snow | https://commons.wikimedia.org/wiki/File:A_fox_sits_in_the_snow_(53482949200).jpg |
| wm15912232 | 퍼블릭 도메인 | fox in snow | https://commons.wikimedia.org/wiki/File:Arctic_Fox_in_the_NE_NPR-A_(50328634661).jpg |
| wm15912242 | 퍼블릭 도메인 | fox in snow | https://commons.wikimedia.org/wiki/File:Arctic_Fox_in_the_NE_NPR-A_(50328798427).jpg |
| wm15912231 | 퍼블릭 도메인 | fox in snow | https://commons.wikimedia.org/wiki/File:Arctic_Fox_in_the_NE_NPR-A_(50328818327).jpg |
| wm31316010 | 퍼블릭 도메인 | fox in snow | https://commons.wikimedia.org/wiki/File:Arctic_fox_(6565982351).jpg |
| wm24833244 | 퍼블릭 도메인 | bear standing | https://commons.wikimedia.org/wiki/File:Bear_standing_among_tall_grasses.jpg |
| wm24833266 | 퍼블릭 도메인 | bear standing | https://commons.wikimedia.org/wiki/File:Bear_standing_on_hind_legs_and_looking_ursus_middendorffi.jpg |
| wm30215118 | 퍼블릭 도메인 | bear standing | https://commons.wikimedia.org/wiki/File:Chief_Standing_Bear,_1877.png |
| wm86430668 | 퍼블릭 도메인 | bear standing | https://commons.wikimedia.org/wiki/File:Performer_at_the_dedication_of_the_Standing_Bear_statue.jpg |
| wm69511595 | 퍼블릭 도메인 | bear standing | https://commons.wikimedia.org/wiki/File:Pipe-tomahawk,_Ponca,_given_by_Standing_Bear_to_attorney_John_Lee_Webster,_1879_-_Native_American_collection_-_Peabody_Museum,_Harvard_University_-_DSC06075.jpg |
| wm6856017 | 퍼블릭 도메인 | deer on road | https://commons.wikimedia.org/wiki/File:Biltmore_Estate_-_deer_park_4.JPG |
| wm33997690 | 퍼블릭 도메인 | deer on road | https://commons.wikimedia.org/wiki/File:CREST_ROAD_ON_UPPER_EMBANKMENT,_SHOWING_MASONRY_UPSTREAM_PARAPET_WALL_(LEFT)_AND_ENTRANCE_TO_DEER_FLAT_NAMPA_CANAL_HEADWORKS_(ALSO_LEFT)._VIEW_TO_WEST._-_Boise_Project,_Deer_HAER_ID,14-NAMPA.V,1B-6.tif |
| wm80264098 | 퍼블릭 도메인 | deer on road | https://commons.wikimedia.org/wiki/File:Coronado_Trail_Scenic_Byway_-_Deer_Along_the_Road_-_NARA_-_7717819.jpg |
| wm15451056 | 퍼블릭 도메인 | deer on road | https://commons.wikimedia.org/wiki/File:County_Road_300N_in_the_Deer_Creek_Valley.jpg |
| wm16236760 | 퍼블릭 도메인 | deer on road | https://commons.wikimedia.org/wiki/File:Deer_Creek_Road_(37503942972).jpg |
| wm34320901 | 퍼블릭 도메인 | pelican | https://commons.wikimedia.org/wiki/File:Brown_Pelicans_C._A._Schaeider.png |
| wm14575201 | CC0 | pelican | https://commons.wikimedia.org/wiki/File:Brown_pelican_(Pelecanus_occidentalis),_Costa_Rica.jpg |
| wm17918581 | CC0 | pelican | https://commons.wikimedia.org/wiki/File:Brown_pelican_(Pelecanus_occidentalis)_in_flight,_Costa_Rica.jpg |
| wm24922744 | 퍼블릭 도메인 | pelican | https://commons.wikimedia.org/wiki/File:Line_art_illustration_black_and_white_of_pelican_bird.jpg |
| wm61696156 | CC0 | pelican | https://commons.wikimedia.org/wiki/File:Pelecanus-onocrotalus-5.jpg |
| wm17066774 | CC0 | flamingo | https://commons.wikimedia.org/wiki/File:American_flamingo_in_Gal%C3%A1pagos_(Phoenicopterus_ruber).jpg |
| wm585393 | 퍼블릭 도메인 | flamingo | https://commons.wikimedia.org/wiki/File:Bristol.zoo.greater.flamingo.arp.jpg |
| wm77058981 | 퍼블릭 도메인 | flamingo | https://commons.wikimedia.org/wiki/File:Calder_Flamingo.jpg |
| wm1491692 | 퍼블릭 도메인 | flamingo | https://commons.wikimedia.org/wiki/File:De_Alice%27s_Abenteuer_im_Wunderland_Carroll_pic_30.jpg |
| wm16631171 | CC0 | flamingo | https://commons.wikimedia.org/wiki/File:Flamingo,_Las_Salinas_Natural_Park,_Ibiza.jpg |
| wm14521218 | CC0 | toad | https://commons.wikimedia.org/wiki/File:Amplexus_Bufo_bufo_2010-03-29.jpg |
| wm73992756 | CC0 | toad | https://commons.wikimedia.org/wiki/File:Au1200kroetebufobufo2018c85.jpg |
| wm6887951 | 퍼블릭 도메인 | toad | https://commons.wikimedia.org/wiki/File:Bufo_bufo_1.jpg |
| wm10981745 | CC0 | toad | https://commons.wikimedia.org/wiki/File:Bufo_bufo_154299385.jpg |
| wm7092559 | 퍼블릭 도메인 | toad | https://commons.wikimedia.org/wiki/File:Bufo_bufo_2009_G1.jpg |
| wm91745199 | 퍼블릭 도메인 | tortoise | https://commons.wikimedia.org/wiki/File:A_Hundred_Fables_of_La_Fontaine_-_The_Tortoise_and_the_two_Ducks.png |
| wm15182264 | CC0 | tortoise | https://commons.wikimedia.org/wiki/File:Black_tortoise_sculpture.jpg |
| wm14834485 | 퍼블릭 도메인 | tortoise | https://commons.wikimedia.org/wiki/File:Engraving_of_Bell%27s_Hinge-back_tortoise.jpg |
| wm14834583 | 퍼블릭 도메인 | tortoise | https://commons.wikimedia.org/wiki/File:Indian_star_tortoise_-_Geochelone_elegans.jpg |
| wm11335523 | CC0 | tortoise | https://commons.wikimedia.org/wiki/File:James_Heath_-_Tortoise_-_B1977.14.8585_-_Yale_Center_for_British_Art.jpg |
| wm53194817 | CC0 | red panda | https://commons.wikimedia.org/wiki/File:Red_Panda_(24685085159).jpg |
| wm65717918 | CC0 | red panda | https://commons.wikimedia.org/wiki/File:Red_Panda_(24715469267).jpg |
| wm46868967 | CC0 | red panda | https://commons.wikimedia.org/wiki/File:Red_Panda_(24774549282).jpg |
| wm53194723 | CC0 | red panda | https://commons.wikimedia.org/wiki/File:Red_Panda_(24986761703).jpg |
| wm47140751 | CC0 | red panda | https://commons.wikimedia.org/wiki/File:Red_Panda_(25193861686).jpg |
| wm24890445 | 퍼블릭 도메인 | walrus | https://commons.wikimedia.org/wiki/File:A_walrus_cow_odobenus_rosmarus_takes_a_nap_on_pack_ice.jpg |
| wm17984154 | 퍼블릭 도메인 | walrus | https://commons.wikimedia.org/wiki/File:Atlantic_walrus_(Odobenus_rosmarus_rosmarus)_NOAA_Photo_Library.jpg |
| wm19016937 | 퍼블릭 도메인 | walrus | https://commons.wikimedia.org/wiki/File:Atlantic_walrus_(Odobenus_rosmarus_rosmarus)_NOAA_Photo_Library_(cropped).jpg |
| wm24890464 | 퍼블릭 도메인 | walrus | https://commons.wikimedia.org/wiki/File:Group_of_walrus_odobenus_rosmarus.jpg |
| wm24890460 | 퍼블릭 도메인 | walrus | https://commons.wikimedia.org/wiki/File:Group_of_walruses_odobenus_rosmarus.jpg |
| wm15213788 | CC0 | hedgehog | https://commons.wikimedia.org/wiki/File:(%D0%81%D0%B6).jpg |
| wm12899894 | 퍼블릭 도메인 | hedgehog | https://commons.wikimedia.org/wiki/File:65.2.1_SL1_hedgehog.jpg |
| wm14957447 | CC0 | hedgehog | https://commons.wikimedia.org/wiki/File:Daurian_Hedgehog_(Mesechinus_dauuricus).tif |
| wm91058909 | 퍼블릭 도메인 | hedgehog | https://commons.wikimedia.org/wiki/File:Erinaceus_roumanicus_2020_G2.jpg |
| wm65619465 | 퍼블릭 도메인 | hedgehog | https://commons.wikimedia.org/wiki/File:Erinacius_(hedgehog)_-_Der_naturen_bloeme_-_Jacob_van_Maerlant_-_KB_KA_16_-_057r_a2.jpg |
| wm10766047 | 퍼블릭 도메인 | mannequin | https://commons.wikimedia.org/wiki/File:(Albi)_Melle_Margouin_en_fourreau_de_mannequin_1900_-_Toulouse-Lautrec_MTL_Inv.09.01.01.jpg |
| wm60426572 | CC0 | mannequin | https://commons.wikimedia.org/wiki/File:-Arrangement_of_12_Female_Mannequin_Heads,_Each_with_Distinct_Physiognomy_and_Period_Hair_Style-_MET_DP106354.jpg |
| wm81990154 | CC0 | mannequin | https://commons.wikimedia.org/wiki/File:Alice_Cosgrove,_Mannequin,_c._1941,_NGA_13284.jpg |
| wm22929212 | 퍼블릭 도메인 | mannequin | https://commons.wikimedia.org/wiki/File:Curiosity_-_Robot_Geologist_and_Chemist_in_One!.jpg |
| wm22884601 | 퍼블릭 도메인 | mannequin | https://commons.wikimedia.org/wiki/File:D%27vantuthe_Saint_H%C3%A9lyi_J%C3%A8rri_Nou%C3%A9_2012_k.jpg |
| wm11261213 | 퍼블릭 도메인 | scarecrow | https://commons.wikimedia.org/wiki/File:6327_Scarecrow-rover-test-wheel-close-up-dumont-dunes-full2.jpg |
| wm11261213 | 퍼블릭 도메인 | scarecrow | https://commons.wikimedia.org/wiki/File:6330_Scarecrow-rover-driver-watching-test-dumont-dunes-full2.jpg |
| wm1050452 | 퍼블릭 도메인 | scarecrow | https://commons.wikimedia.org/wiki/File:LE_MANNEQUIN_DES_CHAMPS.gif |
| wm11235924 | 퍼블릭 도메인 | scarecrow | https://commons.wikimedia.org/wiki/File:Ozma_of_Oz_(1907)_p136.jpg |
| wm15056342 | CC0 | scarecrow | https://commons.wikimedia.org/wiki/File:Pontruet_-_Epouvantail_%C3%A0_l%27entr%C3%A9e_du_village_en_juillet_2024.jpg |
| wm97387395 | 퍼블릭 도메인 | inflatable | https://commons.wikimedia.org/wiki/File:11M_naval_special_warfare_rigid-hull_inflatable_boat_201118-M-QM580-1717.JPG |
| wm5442864 | 퍼블릭 도메인 | inflatable | https://commons.wikimedia.org/wiki/File:Carl_Sandburg%27s_Rootabaga_Stories_(1922),_Frontispiece.jpg |
| wm17995957 | CC0 | inflatable | https://commons.wikimedia.org/wiki/File:Coppel_inflatable_holiday_decorations.jpg |
| wm4922630 | 퍼블릭 도메인 | inflatable | https://commons.wikimedia.org/wiki/File:InflatableBalloons.jpg |
| wm19704478 | CC0 | inflatable | https://commons.wikimedia.org/wiki/File:Inflatable_Park.jpg |
| wm90201256 | 퍼블릭 도메인 | lost shoe | https://commons.wikimedia.org/wiki/File:%27T_Verkeer_Spel_van_Brabant_en_Vlaanderen._(BM_1868,0808.3413_1).jpg |
| wm3712660 | 퍼블릭 도메인 | lost shoe | https://commons.wikimedia.org/wiki/File:Gustave_Courbet,_Femme_nue_couch%C3%A9e,_1862.jpg |
| wm12290390 | 퍼블릭 도메인 | lost shoe | https://commons.wikimedia.org/wiki/File:Gustave_Courbet,_Femme_nue_couch%C3%A9e,_1862FXD.jpg |
| wm14671132 | CC0 | lost shoe | https://commons.wikimedia.org/wiki/File:Lost_%26_Found_by_Joe_Sheehan_-_March_2024_-_04.jpg |
| wm14671132 | CC0 | lost shoe | https://commons.wikimedia.org/wiki/File:Lost_%26_Found_by_Joe_Sheehan_-_March_2024_-_05.jpg |
| wm57122521 | CC0 | statue with pigeon | https://commons.wikimedia.org/wiki/File:Bird_Sitting_on_Statue,_Pla%C3%A7a_de_les_Cascades_(32517168044).jpg |
| wm16420499 | CC0 | statue with pigeon | https://commons.wikimedia.org/wiki/File:Bruxelles_-_Square_des_Blind%C3%A9s_-_Monument_au_Pigeon-Soldat_-_Statue_de_la_Patrie_reconnaissante_et_d%C3%A9poitraill%C3%A9e_(Victor_Voets).jpg |
| wm3343352 | 퍼블릭 도메인 | statue with pigeon | https://commons.wikimedia.org/wiki/File:Cupid_Feeding_Doves-Hermitage.jpg |
| wm15760516 | CC0 | statue with pigeon | https://commons.wikimedia.org/wiki/File:Jeune_fille_aux_pigeons_-_Andr%C3%A9_M%C3%A9ric_(face).jpg |
| wm19039792 | CC0 | statue with pigeon | https://commons.wikimedia.org/wiki/File:L%27Histoire_pigeon_Carrousel.jpg |

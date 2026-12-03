# CVars

[API index](README.md)

Console variables that exist on WoW Forever, from wowless: 1785. Names are as wowless lists them (lower case; the client matches CVar names without regard to case). Blizzard's generated docs do not describe individual CVars.

* **Scope** `account` / `character`: wowless records the value as saved per account or per character; CVars with neither are normally kept per machine in Config.wtf.
* **Flags**: `locked` (65), `readonly` (4), `secure` (82). These are wowless's own fields with no definition in the source data; the names suggest `secure` = cannot be changed by tainted code (in combat or at all), `locked` and `readonly` = not settable by addons. Test before relying on that.

| CVar | Default | Scope | Flags |
|---|---|---|---|
| `accessibilityscreennarrationenabled` | `1` |  |  |
| `accessibilityscreennarrationspeechrate` | `0` |  |  |
| `accessibilityscreennarrationspeechvolume` | `100` |  |  |
| `accessibilityscreennarrationvoice` | `1` |  |  |
| `accountneedsturnstrafedialog` | `1` | account | `locked` |
| `acknowledgedarrowcallouts` | `0` | character |  |
| `actionbuttonusekeydown` | `1` | account | `secure` |
| `actionbuttonusekeyheldspell` | `0` | account | `secure` |
| `actioncombatcameraenable` | `0` |  |  |
| `actionedadventurejournalentries` | (empty) | account | `locked` |
| `addfriendinfoshown` | `0` | account |  |
| `addonchallengemoderestrictionsforced` | `0` |  |  |
| `addonchatrestrictionsforced` | `0` |  |  |
| `addoncombatrestrictionsforced` | `0` |  |  |
| `addonencounterrestrictionsforced` | `0` |  |  |
| `addonloaddebugging` | `0` |  |  |
| `addonmaprestrictionsforced` | `0` |  |  |
| `addonperformancemsgerror` | `0.000000` |  |  |
| `addonperformancemsgoverall` | `0.000000` |  |  |
| `addonperformancemsgwarning` | `0.000000` |  |  |
| `addonpvpmatchrestrictionsforced` | `0` |  |  |
| `advancedcombatlogging` | `0` |  |  |
| `advflyingdynamicfovenabled` | `1` |  |  |
| `advflykeyboardmaxpitchfactor` | `5.000000` | account |  |
| `advflykeyboardmaxturnfactor` | `8.000000` | account |  |
| `advflykeyboardminpitchfactor` | `2.500000` | account |  |
| `advflykeyboardminturnfactor` | `5.000000` | account |  |
| `advflypitchcontrol` | `3` | account |  |
| `advflypitchcontrolcamerachase` | `20.000000` | account |  |
| `advflypitchcontrolgrounddebounce` | `0` | account |  |
| `agentuid` | (empty) |  |  |
| `aibrain` | `0` |  |  |
| `aicontroller` | `0` |  |  |
| `aicontrollereventlog` | `0` |  |  |
| `aieventlog` | `0` |  |  |
| `allowcomparewithtoggle` | `1` | account |  |
| `allowdevpublickey` | `0` |  |  |
| `allowmachideappbinding` | `1` |  |  |
| `allowmachideothersbinding` | `1` |  |  |
| `allowmacquitbinding` | `1` |  |  |
| `allowsoftwarerenderer` | `0` |  |  |
| `allowspectatemode` | `1` |  |  |
| `alwayscompareitems` | `1` | account |  |
| `alwaysshowruneicons` | `0` | account |  |
| `animframeskiplod` | `0` |  |  |
| `arachnophobiamode` | `0` | account |  |
| `areatriggereventlog` | `0` |  |  |
| `areatriggers` | `0` |  |  |
| `assaoadaptivequalitylimit` | `.45` |  |  |
| `assaoblurpasscount` | `2` |  |  |
| `assaodetailshadowstrength` | `0` |  |  |
| `assaofadeoutfrom` | `50.0` |  |  |
| `assaofadeoutto` | `300.0` |  |  |
| `assaohorizonanglethresh` | `0.4` |  |  |
| `assaonormals` | `1` |  |  |
| `assaoradius` | `1.85` |  |  |
| `assaoshadowclamp` | `.98` |  |  |
| `assaoshadowmult` | `1.1` |  |  |
| `assaoshadowpower` | `1.34` |  |  |
| `assaosharpness` | `.98` |  |  |
| `assaotemporalssangleoffset` | `0.0` |  |  |
| `assaotemporalssradiusoffset` | `1.0` |  |  |
| `assistattack` | `0` | character |  |
| `assistedcombathighlight` | `0` | character |  |
| `assistedcombathighlightrpe` | `0` | character |  |
| `assistedcombaticonupdaterate` | `0.100000` | account | `secure` |
| `assistedcombatreducehighlights` | `1` | character |  |
| `asyncassistactions` | `0` |  |  |
| `asynchandlertimeout` | `100` |  |  |
| `asyncthreadsleep` | `0` |  |  |
| `auctionhousedurationdropdown` | `2` | account |  |
| `audiolocale` | (empty) |  |  |
| `auradebugger` | `0` |  |  |
| `auraeventlog` | `0` |  |  |
| `autoacceptquickjoinrequests` | `0` | account |  |
| `autoclearafk` | `1` | account |  |
| `autocompleteresortnamesonrecency` | `1` | account |  |
| `autocompleteusecontext` | `1` | account |  |
| `autocompletewheneditingfromcenter` | `1` | account |  |
| `autodismount` | `1` | account |  |
| `autodismountflying` | `0` | account |  |
| `autofilledmulticastslots` | `0` | character |  |
| `autointeract` | `0` | account |  |
| `autojoinbgvoice` | `0` | account |  |
| `autojoinpartyvoice` | `0` | account |  |
| `autolootdefault` | `0` | account |  |
| `autolootrate` | `150` | character |  |
| `autopushspelltoactionbar` | `1` | character |  |
| `autoquestpopups` | (empty) | character |  |
| `autoquestprogress` | `1` | account |  |
| `autoquestwatch` | `1` | account |  |
| `autorangedcombat` | `1` | character |  |
| `autoselfcast` | `1` | character |  |
| `autostand` | `1` | account | `secure` |
| `autounshift` | `1` | account | `secure` |
| `bankautodepositreagents` | `1` | character |  |
| `bankconfirmtabcleanup` | `1` | account |  |
| `beckontriggereventlog` | `0` |  |  |
| `behaviortree` | `0` |  |  |
| `blizzcon2026coldswapfeatureenabled` | `1` |  |  |
| `blizzcon2026experience` | `0` |  |  |
| `blockchannelinvites` | `0` | character |  |
| `blocktrades` | `0` | character |  |
| `bloomenable` | `0` |  |  |
| `bloomusermult` | `1.000000` |  |  |
| `bodyquota` | `100` |  |  |
| `breakuplargenumbers` | `1` | account |  |
| `brightness` | `50.000000` |  |  |
| `buffdurations` | `1` | account |  |
| `caadebuffselfalert` | `0` | account |  |
| `caaenabled` | `0` | account |  |
| `caainterruptcast` | `0` | account |  |
| `caainterruptcastsuccess` | `0` | account |  |
| `caapartyhealthfrequency` | `0` | account |  |
| `caapartyhealthpercent` | `0` | account |  |
| `caapartyhealthvoice` | `0` | account |  |
| `caapartyhealthvolume` | `100` | account |  |
| `caaplayercastformat` | `4` | account |  |
| `caaplayercastmintime` | `1.500000` | account |  |
| `caaplayercastmode` | `0` | account |  |
| `caaplayercastthrottle` | `0.000000` | account |  |
| `caaplayercastvoice` | `0` | account |  |
| `caaplayercastvolume` | `100` | account |  |
| `caaplayerhealthformat` | `1` | account |  |
| `caaplayerhealthpercent` | `0` | account |  |
| `caaplayerhealththrottle` | `0.000000` | account |  |
| `caaplayerhealthvoice` | `0` | account |  |
| `caaplayerhealthvolume` | `100` | account |  |
| `caapulseplayerhealthpercent` | `0` | account |  |
| `caapulseplayerhealthvolume` | `100` | account |  |
| `caaresource1formats` | (empty) | character |  |
| `caaresource1percents` | (empty) | character |  |
| `caaresource1throttle` | `0.000000` | character |  |
| `caaresource1voice` | (empty) | character |  |
| `caaresource1volume` | (empty) | character |  |
| `caaresource2formats` | (empty) | character |  |
| `caaresource2percents` | (empty) | character |  |
| `caaresource2throttle` | `0.000000` | character |  |
| `caaresource2voice` | (empty) | character |  |
| `caaresource2volume` | (empty) | character |  |
| `caasaycombatend` | `1` | account |  |
| `caasaycombatstart` | `1` | account |  |
| `caasayiftargeted` | (empty) | character |  |
| `caasaytargetname` | `1` | account |  |
| `caasayyourdebuffs` | `1` | account |  |
| `caasayyourdebuffsformat` | `0` | account |  |
| `caasayyourdebuffsminduration` | `1.500000` | account |  |
| `caasayyourdebuffsvoice` | `0` | account |  |
| `caasayyourdebuffsvolume` | `100` | account |  |
| `caaspeed` | `0` | account |  |
| `caatargetcastformat` | `0` | account |  |
| `caatargetcastmintime` | `1.500000` | account |  |
| `caatargetcastmode` | `0` | account |  |
| `caatargetcastthrottle` | `0.000000` | account |  |
| `caatargetcastvoice` | `0` | account |  |
| `caatargetcastvolume` | `100` | account |  |
| `caatargetdeathbehavior` | `0` | account |  |
| `caatargethealthformat` | `3` | account |  |
| `caatargethealthpercent` | `2` | account |  |
| `caatargethealththrottle` | `0.000000` | account |  |
| `caatargethealthvoice` | `0` | account |  |
| `caatargethealthvolume` | `100` | account |  |
| `caavoice` | `0` | account |  |
| `caavolume` | `100` | account |  |
| `calendarshowbattlegrounds` | `1` | character |  |
| `calendarshowdarkmoon` | `1` | character |  |
| `calendarshowholidays` | `1` | character |  |
| `calendarshowlockouts` | `1` | character |  |
| `calendarshowresets` | `0` | character |  |
| `calendarshowweeklyholidays` | `1` | character |  |
| `camerabobbing` | `0` |  |  |
| `camerabobbingsmoothspeed` | `0.800000` | account |  |
| `cameracustomviewsmoothing` | `0` | account |  |
| `cameradistancemaxzoomfactor` | `1.000000` | account |  |
| `cameradistanceratemult` | `1.000000` | account |  |
| `cameradive` | `1` | account |  |
| `camerafollowgamepadadjustdelay` | `1.000000` | account |  |
| `camerafollowgamepadadjusteasein` | `1.000000` | account |  |
| `camerafollowonstick` | `0` | account |  |
| `camerafollowpitchdeadzone` | `5.000000` | account |  |
| `camerafollowpitchoffset` | `15.000000` | account |  |
| `camerafollowpitchspeed` | `1.000000` | account |  |
| `camerafollowpitchstrength` | `0.700000` | account |  |
| `camerafollowsnapcharacterangle` | `45.000000` | account |  |
| `camerafollowtargetcombat` | `1` | account |  |
| `camerafollowyawspeed` | `1.000000` | account |  |
| `camerafov` | `90.000000` |  |  |
| `camerafovsmoothspeed` | `0.500000` | account |  |
| `cameragroundsmoothspeed` | `7.500000` | account |  |
| `cameraheightignorestandstate` | `0` | account |  |
| `cameraindirectoffset` | `6.000000` | account |  |
| `cameraindirectvisibility` | `1` | account |  |
| `camerakeepcharactercentered` | `1` | account |  |
| `camerapitchmovespeed` | `90.000000` | account |  |
| `camerapitchsmoothmax` | `23.000000` | account |  |
| `camerapitchsmoothmin` | `0.000000` | account |  |
| `camerapitchsmoothspeed` | `45.000000` | account |  |
| `camerapivot` | `1` | account |  |
| `camerapivotdxmax` | `0.050000` | account |  |
| `camerapivotdymin` | `0.000000` | account |  |
| `camerareduceunexpectedmovement` | `0` | account |  |
| `camerasaveddistance` | `5.550000` | character |  |
| `camerasavedpetbattledistance` | `10.000000` | character |  |
| `camerasavedpitch` | `10.000000` | character |  |
| `camerasavedvehicledistance` | `-1.000000` | character |  |
| `camerasmooth` | `1` | account |  |
| `camerasmoothalwaysfeardelay` | `0.000000` | account |  |
| `camerasmoothalwaysfearfactor` | `1.000000` | account |  |
| `camerasmoothalwaysidledelay` | `0.000000` | account |  |
| `camerasmoothalwaysidlefactor` | `1.000000` | account |  |
| `camerasmoothalwaysmovedelay` | `0.000000` | account |  |
| `camerasmoothalwaysmovefactor` | `1.000000` | account |  |
| `camerasmoothalwaysstopdelay` | `0.000000` | account |  |
| `camerasmoothalwaysstopfactor` | `1.000000` | account |  |
| `camerasmoothalwaysstrafedelay` | `0.000000` | account |  |
| `camerasmoothalwaysstrafefactor` | `1.000000` | account |  |
| `camerasmoothalwaystrackdelay` | `0.000000` | account |  |
| `camerasmoothalwaystrackfactor` | `1.000000` | account |  |
| `camerasmoothalwaysturndelay` | `0.000000` | account |  |
| `camerasmoothalwaysturnfactor` | `1.000000` | account |  |
| `camerasmoothneverfeardelay` | `0.000000` | account |  |
| `camerasmoothneverfearfactor` | `0.000000` | account |  |
| `camerasmoothneveridledelay` | `0.000000` | account |  |
| `camerasmoothneveridlefactor` | `0.000000` | account |  |
| `camerasmoothnevermovedelay` | `0.000000` | account |  |
| `camerasmoothnevermovefactor` | `0.000000` | account |  |
| `camerasmoothneverstopdelay` | `0.000000` | account |  |
| `camerasmoothneverstopfactor` | `0.000000` | account |  |
| `camerasmoothneverstrafedelay` | `0.000000` | account |  |
| `camerasmoothneverstrafefactor` | `0.000000` | account |  |
| `camerasmoothnevertrackdelay` | `0.000000` | account |  |
| `camerasmoothnevertrackfactor` | `0.000000` | account |  |
| `camerasmoothneverturndelay` | `0.000000` | account |  |
| `camerasmoothneverturnfactor` | `0.000000` | account |  |
| `camerasmoothpitch` | `1` | account |  |
| `camerasmoothsmarterfeardelay` | `0.400000` | account |  |
| `camerasmoothsmarterfearfactor` | `10.000000` | account |  |
| `camerasmoothsmarteridledelay` | `0.000000` | account |  |
| `camerasmoothsmarteridlefactor` | `0.000000` | account |  |
| `camerasmoothsmartermovedelay` | `0.000000` | account |  |
| `camerasmoothsmartermovefactor` | `1.000000` | account |  |
| `camerasmoothsmarterstopdelay` | `0.000000` | account |  |
| `camerasmoothsmarterstopfactor` | `0.000000` | account |  |
| `camerasmoothsmarterstrafedelay` | `0.000000` | account |  |
| `camerasmoothsmarterstrafefactor` | `1.000000` | account |  |
| `camerasmoothsmartertrackdelay` | `0.400000` | account |  |
| `camerasmoothsmartertrackfactor` | `10.000000` | account |  |
| `camerasmoothsmarterturndelay` | `0.000000` | account |  |
| `camerasmoothsmarterturnfactor` | `1.000000` | account |  |
| `camerasmoothsmartfeardelay` | `0.400000` | account |  |
| `camerasmoothsmartfearfactor` | `10.000000` | account |  |
| `camerasmoothsmartidledelay` | `0.000000` | account |  |
| `camerasmoothsmartidlefactor` | `0.000000` | account |  |
| `camerasmoothsmartmovedelay` | `0.000000` | account |  |
| `camerasmoothsmartmovefactor` | `1.000000` | account |  |
| `camerasmoothsmartstopdelay` | `0.000000` | account |  |
| `camerasmoothsmartstopfactor` | `0.000000` | account |  |
| `camerasmoothsmartstrafedelay` | `0.000000` | account |  |
| `camerasmoothsmartstrafefactor` | `1.000000` | account |  |
| `camerasmoothsmarttrackdelay` | `0.400000` | account |  |
| `camerasmoothsmarttrackfactor` | `10.000000` | account |  |
| `camerasmoothsmartturndelay` | `0.000000` | account |  |
| `camerasmoothsmartturnfactor` | `1.000000` | account |  |
| `camerasmoothsplinefeardelay` | `0.000000` | account |  |
| `camerasmoothsplinefearfactor` | `4.000000` | account |  |
| `camerasmoothsplineidledelay` | `0.000000` | account |  |
| `camerasmoothsplineidlefactor` | `4.000000` | account |  |
| `camerasmoothsplinemovedelay` | `0.000000` | account |  |
| `camerasmoothsplinemovefactor` | `1.000000` | account |  |
| `camerasmoothsplinestopdelay` | `0.000000` | account |  |
| `camerasmoothsplinestopfactor` | `4.000000` | account |  |
| `camerasmoothsplinestrafedelay` | `0.000000` | account |  |
| `camerasmoothsplinestrafefactor` | `1.000000` | account |  |
| `camerasmoothsplinetrackdelay` | `0.000000` | account |  |
| `camerasmoothsplinetrackfactor` | `4.000000` | account |  |
| `camerasmoothsplineturndelay` | `0.000000` | account |  |
| `camerasmoothsplineturnfactor` | `1.000000` | account |  |
| `camerasmoothstyle` | `4` | account |  |
| `camerasmoothtimemax` | `2.000000` | account |  |
| `camerasmoothtimemin` | `0.100000` | account |  |
| `camerasmoothtrackingstyle` | `4` | account |  |
| `camerasmoothviewdataalwaysdistancedelay` | `0.000000` | account |  |
| `camerasmoothviewdataalwaysdistancefactor` | `0.000000` | account |  |
| `camerasmoothviewdataalwayspitchdelay` | `0.000000` | account |  |
| `camerasmoothviewdataalwayspitchfactor` | `1.000000` | account |  |
| `camerasmoothviewdataalwaysyawdelay` | `0.000000` | account |  |
| `camerasmoothviewdataalwaysyawfactor` | `1.000000` | account |  |
| `camerasmoothviewdataneverdistancedelay` | `0.000000` | account |  |
| `camerasmoothviewdataneverdistancefactor` | `0.000000` | account |  |
| `camerasmoothviewdataneverpitchdelay` | `0.000000` | account |  |
| `camerasmoothviewdataneverpitchfactor` | `0.000000` | account |  |
| `camerasmoothviewdataneveryawdelay` | `0.000000` | account |  |
| `camerasmoothviewdataneveryawfactor` | `0.000000` | account |  |
| `camerasmoothviewdatasmartdistancedelay` | `0.000000` | account |  |
| `camerasmoothviewdatasmartdistancefactor` | `0.000000` | account |  |
| `camerasmoothviewdatasmarterdistancedelay` | `0.000000` | account |  |
| `camerasmoothviewdatasmarterdistancefactor` | `0.000000` | account |  |
| `camerasmoothviewdatasmarterpitchdelay` | `0.000000` | account |  |
| `camerasmoothviewdatasmarterpitchfactor` | `1.000000` | account |  |
| `camerasmoothviewdatasmarteryawdelay` | `0.000000` | account |  |
| `camerasmoothviewdatasmarteryawfactor` | `1.000000` | account |  |
| `camerasmoothviewdatasmartpitchdelay` | `0.000000` | account |  |
| `camerasmoothviewdatasmartpitchfactor` | `0.000000` | account |  |
| `camerasmoothviewdatasmartyawdelay` | `0.000000` | account |  |
| `camerasmoothviewdatasmartyawfactor` | `1.000000` | account |  |
| `camerasmoothviewdatasplinedistancedelay` | `0.000000` | account |  |
| `camerasmoothviewdatasplinedistancefactor` | `0.000000` | account |  |
| `camerasmoothviewdatasplinepitchdelay` | `0.000000` | account |  |
| `camerasmoothviewdatasplinepitchfactor` | `1.000000` | account |  |
| `camerasmoothviewdatasplineyawdelay` | `0.000000` | account |  |
| `camerasmoothviewdatasplineyawfactor` | `1.000000` | account |  |
| `camerasmoothyaw` | `1` | account |  |
| `camerasubmergepitch` | `18.000000` | account |  |
| `camerasurfacepitch` | `0.000000` | account |  |
| `cameratargetsmoothspeed` | `90.000000` | account |  |
| `cameraterraintilt` | `0` | account |  |
| `cameraterraintiltalwaysfallabsorb` | `1.000000` | account |  |
| `cameraterraintiltalwaysfalldelay` | `0.000000` | account |  |
| `cameraterraintiltalwaysfallfactor` | `0.750000` | account |  |
| `cameraterraintiltalwaysfearabsorb` | `1.000000` | account |  |
| `cameraterraintiltalwaysfeardelay` | `0.000000` | account |  |
| `cameraterraintiltalwaysfearfactor` | `1.000000` | account |  |
| `cameraterraintiltalwaysidleabsorb` | `1.000000` | account |  |
| `cameraterraintiltalwaysidledelay` | `0.000000` | account |  |
| `cameraterraintiltalwaysidlefactor` | `1.000000` | account |  |
| `cameraterraintiltalwaysjumpabsorb` | `0.000000` | account |  |
| `cameraterraintiltalwaysjumpdelay` | `0.000000` | account |  |
| `cameraterraintiltalwaysjumpfactor` | `-1.000000` | account |  |
| `cameraterraintiltalwaysmoveabsorb` | `1.000000` | account |  |
| `cameraterraintiltalwaysmovedelay` | `0.000000` | account |  |
| `cameraterraintiltalwaysmovefactor` | `1.000000` | account |  |
| `cameraterraintiltalwaysstrafeabsorb` | `1.000000` | account |  |
| `cameraterraintiltalwaysstrafedelay` | `0.000000` | account |  |
| `cameraterraintiltalwaysstrafefactor` | `1.000000` | account |  |
| `cameraterraintiltalwaysswimabsorb` | `0.000000` | account |  |
| `cameraterraintiltalwaysswimdelay` | `0.000000` | account |  |
| `cameraterraintiltalwaysswimfactor` | `1.000000` | account |  |
| `cameraterraintiltalwaystaxiabsorb` | `0.000000` | account |  |
| `cameraterraintiltalwaystaxidelay` | `0.000000` | account |  |
| `cameraterraintiltalwaystaxifactor` | `1.000000` | account |  |
| `cameraterraintiltalwaystrackabsorb` | `1.000000` | account |  |
| `cameraterraintiltalwaystrackdelay` | `0.000000` | account |  |
| `cameraterraintiltalwaystrackfactor` | `1.000000` | account |  |
| `cameraterraintiltalwaysturnabsorb` | `1.000000` | account |  |
| `cameraterraintiltalwaysturndelay` | `0.000000` | account |  |
| `cameraterraintiltalwaysturnfactor` | `1.000000` | account |  |
| `cameraterraintiltneverfallabsorb` | `0.000000` | account |  |
| `cameraterraintiltneverfalldelay` | `0.000000` | account |  |
| `cameraterraintiltneverfallfactor` | `-1.000000` | account |  |
| `cameraterraintiltneverfearabsorb` | `0.000000` | account |  |
| `cameraterraintiltneverfeardelay` | `0.000000` | account |  |
| `cameraterraintiltneverfearfactor` | `-1.000000` | account |  |
| `cameraterraintiltneveridleabsorb` | `0.000000` | account |  |
| `cameraterraintiltneveridledelay` | `0.000000` | account |  |
| `cameraterraintiltneveridlefactor` | `-1.000000` | account |  |
| `cameraterraintiltneverjumpabsorb` | `0.000000` | account |  |
| `cameraterraintiltneverjumpdelay` | `0.000000` | account |  |
| `cameraterraintiltneverjumpfactor` | `-1.000000` | account |  |
| `cameraterraintiltnevermoveabsorb` | `0.000000` | account |  |
| `cameraterraintiltnevermovedelay` | `0.000000` | account |  |
| `cameraterraintiltnevermovefactor` | `-1.000000` | account |  |
| `cameraterraintiltneverstrafeabsorb` | `0.000000` | account |  |
| `cameraterraintiltneverstrafedelay` | `0.000000` | account |  |
| `cameraterraintiltneverstrafefactor` | `-1.000000` | account |  |
| `cameraterraintiltneverswimabsorb` | `0.000000` | account |  |
| `cameraterraintiltneverswimdelay` | `0.000000` | account |  |
| `cameraterraintiltneverswimfactor` | `-1.000000` | account |  |
| `cameraterraintiltnevertaxiabsorb` | `0.000000` | account |  |
| `cameraterraintiltnevertaxidelay` | `0.000000` | account |  |
| `cameraterraintiltnevertaxifactor` | `-1.000000` | account |  |
| `cameraterraintiltnevertrackabsorb` | `0.000000` | account |  |
| `cameraterraintiltnevertrackdelay` | `0.000000` | account |  |
| `cameraterraintiltnevertrackfactor` | `-1.000000` | account |  |
| `cameraterraintiltneverturnabsorb` | `0.000000` | account |  |
| `cameraterraintiltneverturndelay` | `0.000000` | account |  |
| `cameraterraintiltneverturnfactor` | `-1.000000` | account |  |
| `cameraterraintiltsmarterfallabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmarterfalldelay` | `0.000000` | account |  |
| `cameraterraintiltsmarterfallfactor` | `0.750000` | account |  |
| `cameraterraintiltsmarterfearabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmarterfeardelay` | `0.000000` | account |  |
| `cameraterraintiltsmarterfearfactor` | `1.000000` | account |  |
| `cameraterraintiltsmarteridleabsorb` | `0.000000` | account |  |
| `cameraterraintiltsmarteridledelay` | `0.000000` | account |  |
| `cameraterraintiltsmarteridlefactor` | `-1.000000` | account |  |
| `cameraterraintiltsmarterjumpabsorb` | `0.000000` | account |  |
| `cameraterraintiltsmarterjumpdelay` | `0.000000` | account |  |
| `cameraterraintiltsmarterjumpfactor` | `-1.000000` | account |  |
| `cameraterraintiltsmartermoveabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmartermovedelay` | `0.000000` | account |  |
| `cameraterraintiltsmartermovefactor` | `1.000000` | account |  |
| `cameraterraintiltsmarterstrafeabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmarterstrafedelay` | `0.000000` | account |  |
| `cameraterraintiltsmarterstrafefactor` | `1.000000` | account |  |
| `cameraterraintiltsmarterswimabsorb` | `0.000000` | account |  |
| `cameraterraintiltsmarterswimdelay` | `0.000000` | account |  |
| `cameraterraintiltsmarterswimfactor` | `1.000000` | account |  |
| `cameraterraintiltsmartertaxiabsorb` | `0.000000` | account |  |
| `cameraterraintiltsmartertaxidelay` | `0.000000` | account |  |
| `cameraterraintiltsmartertaxifactor` | `1.000000` | account |  |
| `cameraterraintiltsmartertrackabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmartertrackdelay` | `0.000000` | account |  |
| `cameraterraintiltsmartertrackfactor` | `1.000000` | account |  |
| `cameraterraintiltsmarterturnabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmarterturndelay` | `0.000000` | account |  |
| `cameraterraintiltsmarterturnfactor` | `1.000000` | account |  |
| `cameraterraintiltsmartfallabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmartfalldelay` | `0.000000` | account |  |
| `cameraterraintiltsmartfallfactor` | `0.750000` | account |  |
| `cameraterraintiltsmartfearabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmartfeardelay` | `0.000000` | account |  |
| `cameraterraintiltsmartfearfactor` | `1.000000` | account |  |
| `cameraterraintiltsmartidleabsorb` | `0.000000` | account |  |
| `cameraterraintiltsmartidledelay` | `0.000000` | account |  |
| `cameraterraintiltsmartidlefactor` | `-1.000000` | account |  |
| `cameraterraintiltsmartjumpabsorb` | `0.000000` | account |  |
| `cameraterraintiltsmartjumpdelay` | `0.000000` | account |  |
| `cameraterraintiltsmartjumpfactor` | `-1.000000` | account |  |
| `cameraterraintiltsmartmoveabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmartmovedelay` | `0.000000` | account |  |
| `cameraterraintiltsmartmovefactor` | `1.000000` | account |  |
| `cameraterraintiltsmartstrafeabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmartstrafedelay` | `0.000000` | account |  |
| `cameraterraintiltsmartstrafefactor` | `1.000000` | account |  |
| `cameraterraintiltsmartswimabsorb` | `0.000000` | account |  |
| `cameraterraintiltsmartswimdelay` | `0.000000` | account |  |
| `cameraterraintiltsmartswimfactor` | `1.000000` | account |  |
| `cameraterraintiltsmarttaxiabsorb` | `0.000000` | account |  |
| `cameraterraintiltsmarttaxidelay` | `0.000000` | account |  |
| `cameraterraintiltsmarttaxifactor` | `1.000000` | account |  |
| `cameraterraintiltsmarttrackabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmarttrackdelay` | `0.000000` | account |  |
| `cameraterraintiltsmarttrackfactor` | `1.000000` | account |  |
| `cameraterraintiltsmartturnabsorb` | `1.000000` | account |  |
| `cameraterraintiltsmartturndelay` | `0.000000` | account |  |
| `cameraterraintiltsmartturnfactor` | `1.000000` | account |  |
| `cameraterraintiltsplinefallabsorb` | `1.000000` | account |  |
| `cameraterraintiltsplinefalldelay` | `0.000000` | account |  |
| `cameraterraintiltsplinefallfactor` | `0.750000` | account |  |
| `cameraterraintiltsplinefearabsorb` | `1.000000` | account |  |
| `cameraterraintiltsplinefeardelay` | `0.000000` | account |  |
| `cameraterraintiltsplinefearfactor` | `1.000000` | account |  |
| `cameraterraintiltsplineidleabsorb` | `0.000000` | account |  |
| `cameraterraintiltsplineidledelay` | `0.000000` | account |  |
| `cameraterraintiltsplineidlefactor` | `-1.000000` | account |  |
| `cameraterraintiltsplinejumpabsorb` | `0.000000` | account |  |
| `cameraterraintiltsplinejumpdelay` | `0.000000` | account |  |
| `cameraterraintiltsplinejumpfactor` | `-1.000000` | account |  |
| `cameraterraintiltsplinemoveabsorb` | `1.000000` | account |  |
| `cameraterraintiltsplinemovedelay` | `0.000000` | account |  |
| `cameraterraintiltsplinemovefactor` | `1.000000` | account |  |
| `cameraterraintiltsplinestrafeabsorb` | `1.000000` | account |  |
| `cameraterraintiltsplinestrafedelay` | `0.000000` | account |  |
| `cameraterraintiltsplinestrafefactor` | `1.000000` | account |  |
| `cameraterraintiltsplineswimabsorb` | `0.000000` | account |  |
| `cameraterraintiltsplineswimdelay` | `0.000000` | account |  |
| `cameraterraintiltsplineswimfactor` | `1.000000` | account |  |
| `cameraterraintiltsplinetaxiabsorb` | `0.000000` | account |  |
| `cameraterraintiltsplinetaxidelay` | `0.000000` | account |  |
| `cameraterraintiltsplinetaxifactor` | `1.000000` | account |  |
| `cameraterraintiltsplinetrackabsorb` | `1.000000` | account |  |
| `cameraterraintiltsplinetrackdelay` | `0.000000` | account |  |
| `cameraterraintiltsplinetrackfactor` | `1.000000` | account |  |
| `cameraterraintiltsplineturnabsorb` | `1.000000` | account |  |
| `cameraterraintiltsplineturndelay` | `0.000000` | account |  |
| `cameraterraintiltsplineturnfactor` | `1.000000` | account |  |
| `cameraterraintilttimemax` | `10.000000` | account |  |
| `cameraterraintilttimemin` | `3.000000` | account |  |
| `cameraview` | `2` | account |  |
| `cameraviewblendstyle` | `1` | account |  |
| `camerawatercollision` | `0` | account |  |
| `camerayawmovespeed` | `180.000000` | account |  |
| `camerayawsmoothmax` | `0.000000` | account |  |
| `camerayawsmoothmin` | `0.000000` | account |  |
| `camerayawsmoothspeed` | `180.000000` | account |  |
| `camerazoomspeed` | `20.000000` | account |  |
| `camerazsmooth` | `1` | account |  |
| `canusequestitemwithleftclick` | `0` |  |  |
| `cascontainersizelimit` | `0` |  |  |
| `categorizetrainerui` | `0` | account |  |
| `characterframecollapsed` | `0` | character |  |
| `characterneedsturnstrafedialog` | `1` | character | `locked` |
| `charactersocialrestrictionsettingsapplied` | `0` | character | `locked` |
| `chatambiencevolume` | `0.3` |  |  |
| `chatbubbles` | `1` | account |  |
| `chatbubblesparty` | `1` | account |  |
| `chatbubblesraid` | `0` | account |  |
| `chatclasscoloroverride` | `0` |  |  |
| `chatmousescroll` | `1` | account |  |
| `chatmusicvolume` | `0.3` |  |  |
| `chatsoundvolume` | `0.4` |  |  |
| `chatstyle` | `im` | account |  |
| `checkaddonversion` | `1` |  |  |
| `classicstyleworldtext` | `0` |  |  |
| `clientcastdebug` | `0` |  |  |
| `clientcastlimitdebug` | `100` |  |  |
| `clientmessageeventlog` | `0` |  |  |
| `clientsettings_aftermath_by_api_mask` | (empty) |  |  |
| `clientsettings_aftermath_by_gpu_category` | (empty) |  |  |
| `clientsettings_async_compute_by_api_mask` | (empty) |  |  |
| `clientsettings_async_compute_by_gpu_category` | (empty) |  |  |
| `clientsettings_clusteredshading` | (empty) |  |  |
| `clientsettings_cmaa2` | (empty) |  |  |
| `clientsettings_cmd_list_mt_by_api_mask` | (empty) |  |  |
| `clientsettings_cmd_list_mt_by_gpu_category` | (empty) |  |  |
| `clientsettings_copy_queue_by_api_mask` | (empty) |  |  |
| `clientsettings_copy_queue_by_gpu_category` | (empty) |  |  |
| `clientsettings_ctexasynccreate` | (empty) |  |  |
| `clientsettings_fsr` | (empty) |  |  |
| `clientsettings_high_mem_features_by_api_mask` | (empty) |  |  |
| `clientsettings_high_mem_features_by_gpu_category` | (empty) |  |  |
| `clientsettings_low_latency_cbs_by_api_mask` | (empty) |  |  |
| `clientsettings_low_latency_cbs_by_gpu_category` | (empty) |  |  |
| `clientsettings_lowlatency` | (empty) |  |  |
| `clientsettings_lowvramactions` | (empty) |  |  |
| `clientsettings_memoryallocationtraces` | (empty) |  |  |
| `clientsettings_msaa` | (empty) |  |  |
| `clientsettings_needsgxrestart` | (empty) |  |  |
| `clientsettings_opt_features_by_api_mask` | (empty) |  |  |
| `clientsettings_opt_features_by_gpu_category` | (empty) |  |  |
| `clientsettings_ray_tracing_by_api_mask` | (empty) |  |  |
| `clientsettings_ray_tracing_by_gpu_category` | (empty) |  |  |
| `clientsettings_rgb10a2_api` | (empty) |  |  |
| `clientsettings_rgb10a2_cat` | (empty) |  |  |
| `clientsettings_rtshadows` | (empty) |  |  |
| `clientsettings_shader_mt_by_api_mask` | (empty) |  |  |
| `clientsettings_shader_mt_by_gpu_category` | (empty) |  |  |
| `clientsettings_sm6_by_api_mask` | (empty) |  |  |
| `clientsettings_sm6_by_gpu_category` | (empty) |  |  |
| `clientsettings_spellclutter` | (empty) |  |  |
| `clientsettings_volumefog` | (empty) |  |  |
| `clientsettings_work_optims_by_api_mask` | (empty) |  |  |
| `clientsettings_work_optims_by_gpu_category` | (empty) |  |  |
| `clipcursor` | `0` |  |  |
| `cloakfixenabled` | `1` |  |  |
| `closedextraabiltytutorials` | (empty) | character |  |
| `closedinfoframes` | (empty) | character |  |
| `closedinfoframesaccountwide` | (empty) | account |  |
| `closedremixartifacttutorialframes` | `0` | character |  |
| `clubfindercacheexpiry` | `1000` |  |  |
| `clubfindercachependingexpiry` | `5000` |  |  |
| `clubfinderplayerlanguagesettings` | `0` | character |  |
| `clubfinderplayersettings` | `1` | character |  |
| `clusteredshading` | `1` |  |  |
| `cmaa2extrasharpness` | `0` |  |  |
| `cmaa2halffloat` | `1` |  |  |
| `cmaa2quality` | `3` |  |  |
| `collapsedcurrencycategorydefaults` | `0` | character | `locked` |
| `collapsedreputationheaderdefaults` | (empty) | character |  |
| `collapseexpandbuffs` | `1` | character |  |
| `collision` | `0` |  |  |
| `colorblindmode` | `0` | account |  |
| `colorblindsimulator` | `0` |  | `secure` |
| `colorblindweaknessfactor` | `0.5` |  | `secure` |
| `colorchatnamesbyclass` | `0` | account |  |
| `combatlogretentiontime` | `300` | account |  |
| `combatloguniquefilename` | `1` |  |  |
| `combatwarningsenabled` | `1` | account |  |
| `combinedbags` | `0` | account |  |
| `combopointlocation` | `1` |  |  |
| `commentatorlossofcontroliconunitframe` | `1` | account |  |
| `commentatorlossofcontroltextnameplate` | `0` | account |  |
| `commentatorlossofcontroltextunitframe` | `0` | account |  |
| `communitiesshowoffline` | `1` | account |  |
| `componentcompress` | `1` |  |  |
| `componentemissive` | `1` |  |  |
| `componentspecular` | `1` |  |  |
| `componenttexcachesize` | `32` |  |  |
| `componenttexloadlimit` | `16` |  |  |
| `componenttexturelevel` | `0` |  |  |
| `componentthread` | `1` |  |  |
| `consolekey` | `'` |  |  |
| `consoleshowdebugmessages` | `0` |  |  |
| `consoleshowspammessages` | `0` |  |  |
| `contenttrackingfilter` | `1` | character |  |
| `contenttuning` | `0` |  |  |
| `contrast` | `50.000000` |  |  |
| `cooldownviewerenabled` | `0` | character |  |
| `cooldownviewershowunlearned` | `1` | account |  |
| `coordsbytenths` | `1` | account |  |
| `countdownforcooldowns` | `0` | account |  |
| `covenantmissiontutorial` | `0` | character |  |
| `craftingordersonlypreferredarmorcollectable` | `0` |  |  |
| `currencycategoriescollapsed` | `0` | character | `locked` |
| `currentgamemode` | `-1` |  |  |
| `cursorcenteredypos` | `0.6` |  |  |
| `cursorfreelookcentering` | `0` |  |  |
| `cursorfreelookstartdelta` | `0.001` |  |  |
| `cursorsizepreferred` | `-1` |  |  |
| `cursorstickycentering` | `0` |  |  |
| `customdesigneventlog` | `0` |  |  |
| `customwindoweventlog` | `0` |  |  |
| `daltonize` | `1` |  | `secure` |
| `damagecalculator` | `0` |  |  |
| `damagemeterenabled` | `0` | character |  |
| `damagemeterresetonnewinstance` | `0` | character |  |
| `dangerousshipyardmissionwarningalreadyshown` | `0` | character |  |
| `debugtorsotwist` | `0` |  |  |
| `deemphasizeoffspecprimarystats` | `0` | account |  |
| `defaultreputationsorttype` | `2` | account |  |
| `deprecatedwarningthrottle` | `0` |  |  |
| `depthbasedopacity` | `1` |  |  |
| `deselectonclick` | `0` | account |  |
| `developerlog` | `0` |  |  |
| `developerlogfilterdebug` | `0` |  |  |
| `developerlogfiltererror` | `1` |  |  |
| `developerlogfilterfatal` | `1` |  |  |
| `developerlogfilternormal` | `1` |  |  |
| `developerlogfilterspam` | `0` |  |  |
| `developerlogfilterwarning` | `1` |  |  |
| `developerlogwritetofile` | `1` |  |  |
| `digsites` | `1` | character |  |
| `disableadvancedflyingfullscreeneffects` | `0` | account |  |
| `disableadvancedflyingvelocityvfx` | `0` | account |  |
| `disableaelooting` | `0` |  |  |
| `disableautorealmselect` | `0` |  |  |
| `disablehorizonstart` | `0` |  |  |
| `disableservernagle` | `1` |  |  |
| `disablesuggestedlevelactivityfilter` | `0` | account |  |
| `disableuiloaderrordialog` | `0` |  |  |
| `disableuseraddonsbydefault` | `0` |  |  |
| `discordclientenabled` | `1` |  |  |
| `discorddisplayname` | `0` |  |  |
| `displayfreebagslots` | `0` | account |  |
| `displayspellactivationoverlays` | `1` | character |  |
| `displaytemporaryenchanticon` | `1` |  |  |
| `displayworldpvpobjectives` | `1` | account |  |
| `dnmtupdate` | `1` |  |  |
| `donotflashlowhealthwarning` | `0` | account |  |
| `donotshowtwfraudwarning` | `0` |  |  |
| `dontshowequipmentsetsonitems` | `0` | account |  |
| `doodadlodscale` | `100` |  |  |
| `dragonridingracesfilter` | `0` | character |  |
| `dragonridingracesfilterwq` | `1` | character |  |
| `drivedynamicfovenabled` | `1` |  |  |
| `driverversioncheck` | `1` |  |  |
| `driveswapreverseturndirection` | `0` |  |  |
| `dynamiclod` | `1` |  |  |
| `dynamicrenderscale` | `0` |  |  |
| `dynamicrenderscalemin` | `0.333333` |  |  |
| `ejdungeondifficulty` | `0` | character |  |
| `ejlootclass` | `-1` | character |  |
| `ejlootspec` | `0` | character |  |
| `ejraiddifficulty` | `0` | character |  |
| `ejselectedtier` | `0` | character |  |
| `emittercombatrange` | `900.000000` | account |  |
| `emphasizemyspelleffects` | `1` | account |  |
| `empowerminholdstagepercent` | `1.000000` | account |  |
| `empowertapcontrols` | `0` | character |  |
| `empowertapcontrolsreleasethreshold` | `300` | account |  |
| `enableassettracking` | `1` |  |  |
| `enablebgdl` | `1` |  |  |
| `enableblinkapplicationicon` | `1` |  |  |
| `enablecollectiontoasts` | `1` | account |  |
| `enableconnecttophotosharing` | `0` |  |  |
| `enablefloatingcombattext` | `0` | account |  |
| `enablelearnedrecipetoasts` | `1` | account |  |
| `enableloottoasts` | `1` | account |  |
| `enablemouseovercast` | `0` | character | `secure` |
| `enablemousespeed` | `0` |  |  |
| `enablemovepad` | `0` | account |  |
| `enablemultiactionbars` | `0` | character |  |
| `enablepetbattlefloatingcombattext_v2` | `1` |  |  |
| `enablepings` | `1` |  |  |
| `enablepvpnotifyafk` | `1` | account |  |
| `enablequestcachelogging` | `1` |  |  |
| `enablerunespentanim` | `1` |  |  |
| `enablesourcelocationlookup` | `1` |  |  |
| `enablewowmouse` | `0` |  |  |
| `encountertimelineenabled` |  | account |  |
| `encountertimelinehideforotherroles` |  | account | `secure` |
| `encountertimelinehidelongcountdowns` |  | account |  |
| `encountertimelinehidequeuedcountdowns` |  | account |  |
| `encountertimelinehighlightduration` |  | account |  |
| `encountertimelineiconographyenabled` |  | account |  |
| `encountertimelineiconographyhiddenmask` |  | account |  |
| `encountertimelineshowsequencecount` | `0` | account |  |
| `encounterwarningsdefaultmessageduration` | `3500` | account |  |
| `encounterwarningsenabled` | `1` | account |  |
| `encounterwarningshideifnottargetingplayer` | `0` | account | `secure` |
| `encounterwarningslevel` | `0` | account |  |
| `endeavorinitiativeslastpointsmap` | (empty) | account |  |
| `enginesurvey` | `0` |  |  |
| `enginesurveypatch` | `0` |  |  |
| `entityloddist` | `10` |  |  |
| `entitylodoffset` | `10` |  |  |
| `entityshadowfadescale` | `50` |  |  |
| `equipmentmanager` | `1` | character |  |
| `errorfilter` | `all` |  |  |
| `errorlevelmax` | `3` |  |  |
| `errorlevelmin` | `2` |  |  |
| `errors` | `0` |  |  |
| `eventreminders` | (empty) | character | `locked` |
| `eventschedulerlastupdate` | `0` | character |  |
| `excludedcensorsources` | `1` | account |  |
| `exclusivewindowmode` | `0` |  |  |
| `expandbagbar` | `1` | account |  |
| `expandupgradepanel` | `1` |  |  |
| `expandwarbandcharacterlist` | `1` | account |  |
| `externaldefensivesenabled` | `0` | character |  |
| `farclip` | `1000` |  |  |
| `ffxantialiasingmode` | `4` |  |  |
| `ffxdeath` | `1` |  |  |
| `ffxglow` | `1` |  |  |
| `ffxlingeringvenari` | `1` |  |  |
| `ffxnether` | `1` |  |  |
| `ffxvenari` | `1` |  |  |
| `findyourselfanywhere` | `0` | account |  |
| `findyourselfanywhereonlyincombat` | `0` | account |  |
| `findyourselfinbg` | `1` | account |  |
| `findyourselfinbgonlyincombat` | `0` | account |  |
| `findyourselfinraid` | `1` | account |  |
| `findyourselfinraidonlyincombat` | `1` | account |  |
| `findyourselfmode` | `0` | account |  |
| `findyourselfmodecircle` | `0` | account |  |
| `findyourselfmodeicon` | `0` | account |  |
| `findyourselfmodeoutline` | `0` | account |  |
| `flaggedtutorials` | (empty) | account | `locked` |
| `flasherrormessagerepeats` | `1` | account |  |
| `flightanglelookahead` | `0` |  |  |
| `floatingcombattextaurafade_v2` | `0` |  |  |
| `floatingcombattextauras_v2` | `0` |  |  |
| `floatingcombattextcombatdamage_v2` | `1` |  |  |
| `floatingcombattextcombatdamageallautos_v2` | `1` |  |  |
| `floatingcombattextcombatdamagedirectionaloffset_v2` | `1.000000` |  |  |
| `floatingcombattextcombatdamagedirectionalscale_v2` | `0.000000` |  |  |
| `floatingcombattextcombathealing_v2` | `1` |  |  |
| `floatingcombattextcombathealingabsorbself_v2` | `1` |  |  |
| `floatingcombattextcombathealingabsorbtarget_v2` | `1` |  |  |
| `floatingcombattextcombatlogperiodicspells_v2` | `1` |  |  |
| `floatingcombattextcombatstate_v2` | `0` |  |  |
| `floatingcombattextcombopoints_v2` | `0` |  |  |
| `floatingcombattextdamagereduction_v2` | `0` |  |  |
| `floatingcombattextdodgeparrymiss_v2` | `0` |  |  |
| `floatingcombattextenergygains_v2` | `0` |  |  |
| `floatingcombattextfloatmode_v2` | `1` |  |  |
| `floatingcombattextfriendlyhealers_v2` | `0` |  |  |
| `floatingcombattexthonorgains_v2` | `0` |  |  |
| `floatingcombattextlowmanahealth_v2` | `1` |  |  |
| `floatingcombattextperiodicenergygains_v2` | `0` |  |  |
| `floatingcombattextpetmeleedamage_v2` | `1` |  |  |
| `floatingcombattextpetspelldamage_v2` | `1` |  |  |
| `floatingcombattextreactives_v2` | `1` |  |  |
| `floatingcombattextrepchanges_v2` | `0` |  |  |
| `floatingcombattextspellmechanics_v2` | `0` |  |  |
| `floatingcombattextspellmechanicsother_v2` | `0` |  |  |
| `footstepsounds` | `1` |  |  |
| `forceclusteredshading` | `0` |  |  |
| `forceenglishnames` | `0` |  |  |
| `forcegenerateslug` | `0` |  |  |
| `forcelodcheck` | `0` |  |  |
| `forceresolutiondefaulttomaxsize` | `0` |  |  |
| `framebuffercacheforcenoheaps` | `0` |  |  |
| `framescriptfunctioninheritancewarningmode` | `0` |  |  |
| `friendinvitescollapsed` | `0` | account |  |
| `fstack_enabled` | `0` |  |  |
| `fstack_preferparentkeys` | `0` |  |  |
| `fstack_showanchors` | `1` |  |  |
| `fstack_showhidden` | `0` |  |  |
| `fstack_showhighlight` | `1` |  |  |
| `fstack_showraisedframelevels` | `0` |  |  |
| `fstack_showregions` | `1` |  |  |
| `gamedatavisualizer` | `0` |  |  |
| `gamepadanalogmovement` | `1` |  |  |
| `gamepadbackend` | `0` |  |  |
| `gamepadbackpedalthreshold` | `0.600000` |  |  |
| `gamepadcamerafollowonstick` | `0` | account |  |
| `gamepadcamerafollowpitchoffset` | `15.000000` | account |  |
| `gamepadcameralookmaxpitch` | `0` |  |  |
| `gamepadcameralookmaxyaw` | `0` |  |  |
| `gamepadcamerapitchspeed` | `1.000000` |  |  |
| `gamepadcamerasaveddistance` | `5.550000` | character |  |
| `gamepadcamerasavedpetbattledistance` | `10.000000` | character |  |
| `gamepadcamerasavedpitch` | `10.000000` | character |  |
| `gamepadcamerasavedvehicledistance` | `-1.000000` | character |  |
| `gamepadcamerayawspeed` | `1.300000` |  |  |
| `gamepadcompasscustomfilterboss` | `0` | character |  |
| `gamepadcompasscustomfiltercritter` | `0` | character |  |
| `gamepadcompasscustomfilterenemy` | `0` | character |  |
| `gamepadcompasscustomfilterfriendly` | `0` | character |  |
| `gamepadcompasscustomfilterparty` | `0` | character |  |
| `gamepadconstrainedgroundtargetdistanceyds` | `20.000000` |  |  |
| `gamepadconstrainedgroundtargetenabled` | `1` |  | `locked` |
| `gamepadconstrainedgroundtargetmaxrange` | `100.000000` |  | `locked` |
| `gamepadcursorautodisablejump` | `1` |  |  |
| `gamepadcursorautodisablesticks` | `2` |  |  |
| `gamepadcursorautoenable` | `1` |  |  |
| `gamepadcursorcenteredemulation` | `1` |  |  |
| `gamepadcursorcentering` | `0` |  |  |
| `gamepadcursorfortargeting` | `1` |  |  |
| `gamepadcursorleftclick` | `PADRTRIGGER` |  |  |
| `gamepadcursoronlogin` | `1` |  |  |
| `gamepadcursorpushcamera` | `1` |  |  |
| `gamepadcursorrightclick` | `PADRSHOULDER` |  |  |
| `gamepadcursorspeedaccel` | `2` |  |  |
| `gamepadcursorspeedmax` | `1` |  |  |
| `gamepadcursorspeedstart` | `0.1` |  |  |
| `gamepademulatealt` | `none` |  |  |
| `gamepademulatectrl` | `PADLSHOULDER` |  |  |
| `gamepademulateshift` | `PADLTRIGGER` |  |  |
| `gamepademulatetapwindowms` | `350` |  |  |
| `gamepadenable` | `1` |  |  |
| `gamepadenablereticleswingtimer` | `1` |  |  |
| `gamepadfacemovementfreeflying` | `1` |  |  |
| `gamepadfacemovementmaxangle` | `0` |  |  |
| `gamepadfacemovementmaxanglecombat` | `105` |  |  |
| `gamepadfacemovementmount` | `1` |  |  |
| `gamepadfacemovementswimming` | `1` |  |  |
| `gamepadfactioncolor` | `1` |  |  |
| `gamepadfocusstatecolor` | `1` | character |  |
| `gamepadfocusstateopacity` | `0.500000` | character |  |
| `gamepadhudmodifierusestoggle` | `0` | character |  |
| `gamepadinvertpitch` | `0` |  |  |
| `gamepadinvertyaw` | `0` |  |  |
| `gamepadmapedgepandistance` | `50.000000` |  |  |
| `gamepadmapscrollspeed` | `400.000000` |  |  |
| `gamepadmapscrollspeedfullscreen` | `1000.000000` |  |  |
| `gamepadmapzoomspeed` | `2.000000` |  |  |
| `gamepadoverlapmousems` | `2000` |  |  |
| `gamepadpossessbaroverride` | `1` | character |  |
| `gamepadpreferscreentargeting` | `0` | character |  |
| `gamepadraidtargetinghovermode` | `0` | character |  |
| `gamepadraidtargetingstyle` | `1` | character |  |
| `gamepadrunthreshold` | `0.5` |  |  |
| `gamepadshowautoauratooltip` | `1` | account |  |
| `gamepadshowpersistentinputlegend` | `1` | character |  |
| `gamepadsingleactiveid` | `0` |  |  |
| `gamepadstancebaroverride` | `3` | character |  |
| `gamepadstickaxisbuttons` | `0` |  |  |
| `gamepadswapfriendlytargetactions` | `0` |  |  |
| `gamepadswaphostiletargetactions` | `0` |  |  |
| `gamepadswaptargetmodifiers` | `0` |  |  |
| `gamepadtabfriendlytargetaction` | `1` |  |  |
| `gamepadtabhostiletargetaction` | `1` |  |  |
| `gamepadtankturnspeed` | `0` |  |  |
| `gamepadtargetinganalogdeadzone` | `0.600000` |  |  |
| `gamepadtargetinganalogpullbackthreshold` | `0.150000` |  |  |
| `gamepadtargetingmodifiervisualdelay` | `0.350000` | character |  |
| `gamepadtouchcursoraccel` | `1.000000` |  |  |
| `gamepadtouchcursorenable` | `2` |  |  |
| `gamepadtouchcursormovethreshold` | `0.042000` |  |  |
| `gamepadtouchcursorspeed` | `1.000000` |  |  |
| `gamepadtouchtapbuttons` | `0` |  |  |
| `gamepadtouchtapmaxms` | `200` |  |  |
| `gamepadtouchtaponlyclick` | `1` |  |  |
| `gamepadtouchtaprightclick` | `0` |  |  |
| `gamepadturnwithcamera` | `3` |  |  |
| `gamepadusepartytargeting` | `1` |  |  |
| `gamepadvibrationstrength` | `1` |  |  |
| `gameplaycontext` | `0` |  |  |
| `gametip` | `0` |  |  |
| `gamma` | `1.000000` |  |  |
| `garrisoncompletetalent` | `0` | character | `secure` |
| `garrisoncompletetalenttype` | `0` | character | `secure` |
| `giquality` | `1` |  |  |
| `graphicscomputeeffects` | `1` |  |  |
| `graphicsdeptheffects` | `1` |  |  |
| `graphicsenvironmentdetail` | `3` |  |  |
| `graphicsgroundclutter` | `3` |  |  |
| `graphicslightmode` | `0` |  |  |
| `graphicsliquiddetail` | `1` |  |  |
| `graphicsoutlinemode` | `0` |  |  |
| `graphicsparticledensity` | `2` |  |  |
| `graphicspbrliquiddetail` | `0` |  |  |
| `graphicsprojectedtextures` | `1` |  |  |
| `graphicsquality` | `3` |  |  |
| `graphicsshadowquality` | `1` |  |  |
| `graphicsspelldensity` | `3` |  |  |
| `graphicsssao` | `1` |  |  |
| `graphicstextureresolution` | `1` |  |  |
| `graphicsviewdistance` | `3` |  |  |
| `groundeffectdensity` | `16` |  |  |
| `groundeffectdist` | `70` |  |  |
| `groundeffectfade` | `70` |  |  |
| `guildmembernotify` | `1` | account |  |
| `guildnewsfilter` | `0` | character | `locked` |
| `guildrewardscategory` | `0` | character |  |
| `guildrewardsusable` | `0` | character |  |
| `guildshowoffline` | `1` | account |  |
| `gxadapter` | (empty) |  |  |
| `gxafrdevicescount` | `0` |  |  |
| `gxallowcachelessshadermode` | `0` |  |  |
| `gxapi` | `auto` |  |  |
| `gxcompatallowsm6` | `1` |  |  |
| `gxcompatasynccomputequeue` | `1` |  |  |
| `gxcompatasyncshadercompilation` | `1` |  |  |
| `gxcompatcommandlistmultithreading` | `1` |  |  |
| `gxcompatcopyqueue` | `1` |  |  |
| `gxcompatlowlatencycallbacks` | `0` |  |  |
| `gxcompatoptionalgpufeatures` | `1` |  |  |
| `gxcompatworksubmitoptimizations` | `1` |  |  |
| `gxdebugbreaklevel` | `1` |  |  |
| `gxdebuglevel` | `0` |  |  |
| `gxfullscreenresolution` | `auto` |  |  |
| `gxmaxframelatency` | `3` |  |  |
| `gxmaximize` | `1` |  |  |
| `gxmonitor` | `0` |  |  |
| `gxmtalpham2` | `1` |  |  |
| `gxmtalphapass` | `1` |  |  |
| `gxmtbegindraw` | `1` |  |  |
| `gxmtdecals` | `0` |  |  |
| `gxmtdisable` | `0` |  |  |
| `gxmtlightshafts` | `1` |  |  |
| `gxmtmisc` | `1` |  |  |
| `gxmtopaquem2` | `1` |  |  |
| `gxmtopaquem2noreflect` | `1` |  |  |
| `gxmtopaquewmo` | `1` |  |  |
| `gxmtoutlines` | `1` |  |  |
| `gxmtprepass` | `1` |  |  |
| `gxmtrefraction` | `1` |  |  |
| `gxmtshadow` | `1` |  |  |
| `gxmtterrain` | `1` |  |  |
| `gxmttriggeronbegindrawcomplete` | `1` |  |  |
| `gxmtvolfog` | `1` |  |  |
| `gxnewresolution` | `0x0` |  |  |
| `gxprismenabled` | `1` |  |  |
| `gxslowshaderwarnthreshold` | `30000` |  |  |
| `gxwindowedresolution` | `auto` |  |  |
| `hardcoredeathalerttype` | `0` | account |  |
| `hardcoredeathchattype` | `0` | account |  |
| `hardtrackedquests` | (empty) | character | `locked` |
| `hardtrackedworldquests` | (empty) | character | `locked` |
| `hardwarecursor` | `1` |  |  |
| `hasselectedexperiencepreset` | `0` |  |  |
| `hdrbrightness` | `203` |  |  |
| `hdrfactor` | `2.000000` |  |  |
| `hdroutput` | `0` |  |  |
| `hdrpeakbrightness` | `400` |  |  |
| `healhandler` | `0` |  |  |
| `heirloomcollectedfilters` | `0` | account | `locked` |
| `heirloomsourcefilters` | `0` | account | `locked` |
| `hidefastloginloadingscreen` | `0` |  |  |
| `hiderewardedevents` | `0` | character |  |
| `highestunlockedtieredentrancetier` | (empty) | character |  |
| `horizonclip` | `1600` |  |  |
| `horizonstart` | `800` |  |  |
| `hotfixeventlog` | `0` |  |  |
| `hotreloadmodels` | `1` |  |  |
| `houseexterior_hide_decor` | `1` | account |  |
| `housingdecorfreeplaceenabled` | `0` | account |  |
| `housingdecorgridsnapenabled` | `0` | account |  |
| `housingdecorgridvisible` | `1` | account |  |
| `housingdecorlightradiusindicatorsenabled` | `1` | account |  |
| `housingexpertgizmos_scale_frameoffset` | `0.500000` |  |  |
| `housingexpertgizmos_scale_snap` | `0.100000` |  |  |
| `housingexpertgizmos_snaponhold` | `1` |  |  |
| `housinglayout_camera_defaultdistance` | `50.000000` |  |  |
| `housinglayout_camera_dragfriction` | `8.000000` |  |  |
| `housinglayout_camera_dragmomentum` | `0.300000` |  |  |
| `housinglayout_camera_maxdistance` | `120.000000` |  |  |
| `housinglayout_camera_maxdistanceincr` | `5.000000` |  |  |
| `housinglayout_camera_mindistance` | `30.000000` |  |  |
| `housinglayout_camera_smoothness` | `15.000000` |  |  |
| `housinglayout_camera_speed` | `15.000000` |  |  |
| `housingotherdecorlightradiusindicatortype` | `1` | account |  |
| `housingselecteddecorlightradiusindicatortype` | `1` | account |  |
| `housingstoragepanelcollapsed` | `0` |  |  |
| `housingstoragepanelheight` | `615.000000` | account |  |
| `housingstoragepanelwidth` | `530.000000` | account |  |
| `housingtutorialsenabled` | `1` |  |  |
| `hwdetect` | `1` |  |  |
| `imagesharingpublishcooldown` | `5000` |  | `readonly` |
| `impactmodelcollisionmelee` | `1` |  |  |
| `impactmodelcollisionmissile` | `1` |  |  |
| `impactmodelcollisionranged` | `1` |  |  |
| `incompletequestprioritythresholddelta` | `135` |  |  |
| `initialrealmlisttimeout` | `60` |  |  |
| `inputdeviceinterfacestyle` | `0` |  |  |
| `instantquesttext` | `1` | account |  |
| `interactkeywarningtutorial` | `0` | account |  |
| `interactonleftclick` | `1` | account |  |
| `interactquestitems` | `1` | account |  |
| `invalidatedeactivatedhandles` | `1` |  |  |
| `kioskcanautodeletecharacters` | `1` |  | `secure` |
| `kioskcansessionexpire` | `1` |  | `secure` |
| `kioskcharactertemplateset1` | `0` |  | `secure` |
| `kioskcharactertemplateset2` | `0` |  | `secure` |
| `kiosklobbykickseconds` | `30.000000` |  | `secure` |
| `kioskwarmupseconds` | `15.000000` |  | `secure` |
| `lastaddonversion` | `0` |  |  |
| `lastattemptedexternaleventurlhash` | `0` | account | `locked` |
| `lastcharacterindex` | `0` |  |  |
| `lastgarrisonmissiontutorial` | `0` | character |  |
| `lastlockedtieredentrancecompanionabilities` | (empty) | account |  |
| `lastrenownforcovenant1` | `0` | character |  |
| `lastrenownforcovenant2` | `0` | character |  |
| `lastrenownforcovenant3` | `0` | character |  |
| `lastrenownforcovenant4` | `0` | character |  |
| `lastrenownfordelvesseason` | `0` | account |  |
| `lastselectedclubid` | `0` | character |  |
| `lastselectedtieredentrancetier` | (empty) | account |  |
| `lasttalkedtogm` | (empty) | account |  |
| `lasttransmogcustomsetidnospec` | (empty) | character |  |
| `lasttransmogcustomsetidspec1` | (empty) | character |  |
| `lasttransmogcustomsetidspec2` | (empty) | character |  |
| `lasttransmogcustomsetidspec3` | (empty) | character |  |
| `lasttransmogcustomsetidspec4` | (empty) | character |  |
| `lasttransmogoutfitidnospec` | (empty) | character |  |
| `latestsplashscreen` | `0` | character | `secure` |
| `latesttransmogsetsource` | `0` | character | `locked` |
| `launchagent` | `1` |  |  |
| `lfdcollapsedheaders` | (empty) | character | `locked` |
| `lfdselecteddungeons` | (empty) | character | `locked` |
| `lfglistadvancedfilterminrating` | `0` | account | `locked` |
| `lfglistadvancedfilterremovedactivities` | (empty) | account | `locked` |
| `lfglistadvancedfilters` | `0` | account | `locked` |
| `lfglistadvancedfiltersversion` | `0` | account | `locked` |
| `lfglistsearchlanguages` | `0` | account | `locked` |
| `lfgselectedroles` | `0` | character | `locked` |
| `linear` | `1` |  |  |
| `loaddeprecationfallbacks` | `1` |  | `secure` |
| `locale` | (empty) |  |  |
| `locateviewermaxjobs` | `32` |  |  |
| `lockactionbars` | `1` | account |  |
| `lodobjectculldist` | `30` |  |  |
| `lodobjectcullsize` | `15` |  |  |
| `lodobjectfadescale` | `100` |  |  |
| `lodobjectminsize` | `20` |  |  |
| `lodobjectsizescale` | `1` |  |  |
| `lootundermouse` | `1` | account |  |
| `lossofcontrol` | `1` | character |  |
| `lossofcontroldisarm` | `2` | character |  |
| `lossofcontrolfull` | `2` | character |  |
| `lossofcontrolinterrupt` | `2` | character |  |
| `lossofcontrolroot` | `2` | character |  |
| `lossofcontrolsilence` | `2` | character |  |
| `lowlatencymininterval` | `-1` |  |  |
| `lowlatencymode` | `0` |  |  |
| `m2forceadditiveparticlesort` | `0` |  |  |
| `m2useinstancing` | `1` |  |  |
| `m2usethreads` | `1` |  |  |
| `macdisableosshortcuts` | `0` |  |  |
| `macusecommandleftclickasrightclick` | `1` |  |  |
| `macwindowtogglehotkey` | `1` |  |  |
| `majorfactionrenownmap` | (empty) | account |  |
| `mapfade` | `1` | character |  |
| `maxcharactercomponentloadstartsperframe` | `4` |  |  |
| `maxfps` | `120` |  |  |
| `maxfpsbk` | `30` |  |  |
| `maxfpsloading` | `10` |  |  |
| `maximumconnectionattempts` | `2` |  |  |
| `maxlevelspecsused` | `0` | character |  |
| `maxlightcount` |  |  |  |
| `maxlightdist` | `2048` |  |  |
| `maxobservedpetbattles` | `4` |  |  |
| `minfontheight` | `0.000000` |  |  |
| `minicommunitiesframe` | `0` | character |  |
| `minidressupframe` | `0` | character |  |
| `minimapinsidezoom` | `0` | character |  |
| `minimapportalmax` | `99` |  |  |
| `minimapshapeshifttracking` | (empty) | character | `locked` |
| `minimapshowplayercoords` | `1` | account |  |
| `minimaptrackedinfov4` | `2162728` | character |  |
| `minimaptrackingclosestonly` | `1` |  |  |
| `minimaptrackingshowall` | `0` |  |  |
| `minimapzoom` | `0` | character |  |
| `miniworldmap` | `1` | character |  |
| `missingtransmogsourceinitemtooltips` | `0` | character |  |
| `motionsicknessfocalcircle` | `0` | account |  |
| `motionsicknesslandscapedarkening` | `0` | account |  |
| `mountjournalgeneralfilters` | `0` | account | `locked` |
| `mountjournalshowplayer` | `0` | account |  |
| `mountjournalsourcesfilter` | `0` | account | `locked` |
| `mountjournaltypefilter` | `0` | account | `locked` |
| `mouseacceleration` | `-1` |  |  |
| `mousehiddeninrelativemode` | `1` |  |  |
| `mouseinvertpitch` | `0` | account |  |
| `mouseinvertyaw` | `0` | account |  |
| `mousespeed` | `1.1` |  |  |
| `movehistoryeventlog` | `0` |  |  |
| `movepadinpressandholdmode` | `0` | account |  |
| `movepadlocked` | `1` | account |  |
| `moviesubtitle` | `1` |  |  |
| `moviesubtitlebackground` | `2` |  |  |
| `moviesubtitlebackgroundalpha` | `70` |  |  |
| `msaaalphatest` | `1` |  |  |
| `msaaquality` | `0` |  |  |
| `nameplateaurascale` | `1.000000` | account | `secure` |
| `nameplatebottominset` | `0.100000` |  | `secure` |
| `nameplatecastbardisplay` | `[` | account |  |
| `nameplatecheckdistancefortarget` | `0` |  | `secure` |
| `nameplatedebuffpadding` | `0` | account | `secure` |
| `nameplateenemynpcauradisplay` | `G` | account |  |
| `nameplateenemyplayerauradisplay` | `G` | account |  |
| `nameplateforceshowunitname` | `1` |  | `secure` |
| `nameplatefriendlyplayerauradisplay` | `C` | account |  |
| `nameplategameobjectmaxdistance` | `30.000000` | character | `secure` |
| `nameplateinfodisplay` | `D` | account |  |
| `nameplatemaxalpha` | `1.000000` | character | `secure` |
| `nameplatemaxalphadistance` | `40.000000` | character | `secure` |
| `nameplatemaxdistance` | `45.000000` | character | `secure` |
| `nameplatemaxscale` | `1.000000` | character | `secure` |
| `nameplatemaxscaledistance` | `10.000000` | character | `secure` |
| `nameplateminalpha` | `0.600000` | character | `secure` |
| `nameplateminalphadistance` | `10.000000` | character | `secure` |
| `nameplateminscale` | `0.800000` | character | `secure` |
| `nameplateminscaledistance` | `10.000000` | character | `secure` |
| `nameplatemotionspeed` | `0.025000` |  | `secure` |
| `nameplatenotselectedalpha` | `-1.000000` |  | `secure` |
| `nameplateoccludedalphamult` | `0.400000` | character | `secure` |
| `nameplateotheratbase` | `0` | account | `secure` |
| `nameplateoverlaph` | `0.800000` |  | `secure` |
| `nameplateoverlapv` | `1.100000` |  | `secure` |
| `nameplateplayermaxdistance` | `40.000000` | character | `secure` |
| `nameplateplayremovalanimation` | `1` |  | `secure` |
| `nameplateselectedalpha` | `1.000000` | character | `secure` |
| `nameplateselectedscale` | `1.200000` | character | `secure` |
| `nameplateshowall` | `1` | account |  |
| `nameplateshowallpersonalauras` | `0` |  | `secure` |
| `nameplateshowcastbars` | `1` | character | `readonly` `secure` |
| `nameplateshowclasscolor` | `0` | account |  |
| `nameplateshowdebuffsonfriendly` | `1` | character | `secure` |
| `nameplateshowenemies` | `0` | account |  |
| `nameplateshowenemyguardians` | `0` | account | `secure` |
| `nameplateshowenemyminions` | `0` | account |  |
| `nameplateshowenemyminus` | `0` | account | `secure` |
| `nameplateshowenemypets` | `0` | account | `secure` |
| `nameplateshowenemytotems` | `0` | account | `secure` |
| `nameplateshowfriendlyclasscolor` | `0` | account |  |
| `nameplateshowfriendlynpcs` | `0` | account |  |
| `nameplateshowfriendlyplayerguardians` | `0` | account | `secure` |
| `nameplateshowfriendlyplayerminions` | `0` | account |  |
| `nameplateshowfriendlyplayerpets` | `0` | account | `secure` |
| `nameplateshowfriendlyplayers` | `0` | account |  |
| `nameplateshowfriendlyplayertotems` | `0` | account | `secure` |
| `nameplateshowfriendlyrealmname` | `1` | account |  |
| `nameplateshowoffscreen` | `0` | account | `secure` |
| `nameplateshowonlynameforfriendlyplayerunits` | `0` | account |  |
| `nameplateshowself` | `0` | character | `secure` |
| `nameplatesimplifiedscale` | `0.300000` |  | `secure` |
| `nameplatesimplifiedtypes` | `` | account | `secure` |
| `nameplatesize` | `1` | account | `secure` |
| `nameplatestackingtypes` | `` | account |  |
| `nameplatestyle` | `1` | account | `secure` |
| `nameplatetargetbehindmaxdistance` | `0.100000` | character | `secure` |
| `nameplatetargetradialposition` | `0` | account | `secure` |
| `nameplatethreatdisplay` | `` | account |  |
| `nameplatetopinset` | `0.080000` |  | `secure` |
| `nameplateuseclasscolorforfriendlyplayerunitnames` | `0` | account |  |
| `nearclip` | `0.2` |  |  |
| `newdelvesseason` | `1` | character | `secure` |
| `newmythicplusseason` | `1` | character | `secure` |
| `newpvpseason` | `1` | character | `secure` |
| `nobuffdebufffilterontarget` | `1` | character |  |
| `nonemittercombatrange` | `6400.000000` | account |  |
| `notcheddisplaymode` | `1` |  |  |
| `notifiedofnewmail` | `0` | character |  |
| `numcurrencycategories` | `0` | character |  |
| `numreputationheaders` | `0` | character |  |
| `objectselectioncircle` | `1` |  |  |
| `occludedsilhouetteplayer` | `0` | account |  |
| `occlusionmaxjobs` | `5` |  |  |
| `onlyshowcollecteditemsinjournal` | `1` | account |  |
| `optoutingamesurveys` | `0` | account |  |
| `orderhallmissiontutorial` | `0` | character |  |
| `otherrolesazeriteessenceshidden` | `0` | character |  |
| `outdoorminaltitudedistance` | `10` |  |  |
| `outline` | `0` | account |  |
| `outlineenginemode` | `0` |  |  |
| `outlinemodeshowlooteffectwhendisabled` | `0` | account |  |
| `outlinemouseoverfadeduration` | `0.9` |  |  |
| `outlineselectionfadeduration` | `0.32` |  |  |
| `outlinesoftinteractfadeduration` | `0.3` |  |  |
| `overridearchive` | `0` |  |  |
| `overridescreenflash` | `0` | account |  |
| `particledensity` | `100` |  |  |
| `particlemtdensity` | `100` |  |  |
| `particulatesenabled` | `1` |  |  |
| `partybackgroundopacity` | `0.500000` | account |  |
| `partyinvitescollapsed_glue` | `0` |  |  |
| `pathing` | `0` |  |  |
| `pathsmoothing` | `1` |  |  |
| `pbrliquiddetail` | `0` |  |  |
| `pendinginviteinfoshown` | `0` | account |  |
| `performeddeathtutorial` | `0` | account |  |
| `performedvendortutorial` | `0` | account |  |
| `perksactivitiescurrentmonth` | `0` | account |  |
| `perksactivitieslastpoints` | `0` | account |  |
| `perksactivitiespendingcompletion` | (empty) | account | `locked` |
| `persistmovelogontransfer` | `0` |  |  |
| `petjournalfilters` | `0` | account | `locked` |
| `petjournalfilterversion` | `0` | account | `locked` |
| `petjournalsort` | `0` | account | `locked` |
| `petjournalsourcefilters` | `0` | account | `locked` |
| `petjournaltab` | `1` | account |  |
| `petjournaltypefilters` | `0` | account | `locked` |
| `petstableshowexoticonly` | `0` | character |  |
| `petstablesort` | `1` | character |  |
| `phasehistory` | `0` |  |  |
| `physicslevel` | `1` |  |  |
| `pingcategorytutorialshown` | `0` |  |  |
| `pingmode` | `0` |  |  |
| `pingtarget` | `0` |  |  |
| `playercoloroverrides` | (empty) | account |  |
| `playerspawntracking` | `0` |  |  |
| `playintromovie` | `0` |  |  |
| `plunderstormrealm` | `0` |  |  |
| `poishiftcomplete` | `0.3` |  |  |
| `portal` | (empty) |  | `readonly` |
| `preemptivecastenable` | `0` |  |  |
| `preloadloadingdistobject` | `512` |  |  |
| `preloadloadingdistterrain` | `1024` |  |  |
| `preloadplayermodels` | `1` |  |  |
| `preloadstreamingdistobject` | `64` |  |  |
| `preloadstreamingdistterrain` | `256` |  |  |
| `preventosidlesleep` | `0` |  |  |
| `primaryprofessionsfilter` | `1` | character |  |
| `procdebugeventlog` | `0` |  |  |
| `profanityfilter` | `1` | account |  |
| `professionaccessoryslotsexampleshown` | `0` | character |  |
| `professionsallocatebestqualityreagents` | `1` | account |  |
| `professionsallocatebestqualityreagentscustomer` | `1` | account |  |
| `professionsflyouthideunowned` | `0` | character |  |
| `professionsorderdurationdropdown` | `2` | account |  |
| `professionsorderrecipientdropdown` | `1` | account |  |
| `professiontoolslotsexampleshown` | `0` | character |  |
| `projectedtextures` | `0` |  |  |
| `pushtotalksound` | `0` | account |  |
| `pvpframesdisplayclasscolor` | `0` | character |  |
| `pvpframesdisplayonlyhealerpowerbars` | `0` | character |  |
| `pvpframesdisplaypowerbars` | `0` | character |  |
| `pvpframeshealthtext` | `none` | character |  |
| `pvpoptiondisplaypets` | `0` | character |  |
| `pvpselectedroles` | `0` | character | `locked` |
| `questeventlog` | `0` |  |  |
| `questlogopen` | `1` | character |  |
| `questpoi` | `1` | character |  |
| `questpoilocalstory` | `1` | character |  |
| `questpoiwq` | `1` | character |  |
| `questtextcontrast` | `0` |  |  |
| `raidclusteredshading` | `1` |  |  |
| `raidcomponenttexturelevel` | `0` |  |  |
| `raiddepthbasedopacity` | `1` |  |  |
| `raiddoodadlodscale` | `100` |  |  |
| `raidentityloddist` | `10` |  |  |
| `raidentityshadowfadescale` | `10` |  |  |
| `raidfarclip` | `1000` |  |  |
| `raidframescenterbigdefensive` | `1` | character |  |
| `raidframesdispelindicatoranimatedborder` | `0` | character |  |
| `raidframesdispelindicatoroverlay` | `1` | character |  |
| `raidframesdispelindicatoroverlayanimation` | `0` | character |  |
| `raidframesdispelindicatortype` | `2` | character |  |
| `raidframesdisplayaggrohighlight` | `1` | character |  |
| `raidframesdisplaybuffs` | `1` | character |  |
| `raidframesdisplayclasscolor` | `0` | character |  |
| `raidframesdisplaydebuffs` | `1` | character |  |
| `raidframesdisplayincomingheals` | `1` | character |  |
| `raidframesdisplaylargerrolespecificdebuffs` | `1` | character |  |
| `raidframesdisplayonlydispellabledebuffs` | `0` | character |  |
| `raidframesdisplayonlyhealerpowerbars` | `0` | character |  |
| `raidframesdisplaypowerbars` | `0` | character |  |
| `raidframeshealthbarcolor` | `FF2B9305` | character |  |
| `raidframeshealthbarcolorbg` | `FF141414` | character |  |
| `raidframeshealthtext` | `none` | character |  |
| `raidframesheight` | `36` | character |  |
| `raidframesposition` | (empty) | character |  |
| `raidframeswidth` | `72` | character |  |
| `raidgiquality` | `1` |  |  |
| `raidgraphicscomputeeffects` | `1` |  |  |
| `raidgraphicsdeptheffects` | `1` |  |  |
| `raidgraphicsenvironmentdetail` | `3` |  |  |
| `raidgraphicsgroundclutter` | `3` |  |  |
| `raidgraphicslightmode` | `0` |  |  |
| `raidgraphicsliquiddetail` | `1` |  |  |
| `raidgraphicsoutlinemode` | `0` |  |  |
| `raidgraphicsparticledensity` | `2` |  |  |
| `raidgraphicspbrliquiddetail` | `0` |  |  |
| `raidgraphicsprojectedtextures` | `1` |  |  |
| `raidgraphicsquality` | `3` |  |  |
| `raidgraphicsshadowquality` | `1` |  |  |
| `raidgraphicsspelldensity` | `3` |  |  |
| `raidgraphicsssao` | `1` |  |  |
| `raidgraphicstextureresolution` | `1` |  |  |
| `raidgraphicsviewdistance` | `3` |  |  |
| `raidgroundeffectdensity` | `16` |  |  |
| `raidgroundeffectdist` | `70` |  |  |
| `raidgroundeffectfade` | `70` |  |  |
| `raidhorizonclip` | `1600` |  |  |
| `raidhorizonstart` | `800` |  |  |
| `raidlodobjectculldist` | `30` |  |  |
| `raidlodobjectcullsize` | `15` |  |  |
| `raidlodobjectfadescale` | `100` |  |  |
| `raidlodobjectminsize` | `20` |  |  |
| `raidoptiondisplaymaintankandassist` | `1` | character |  |
| `raidoptiondisplaypets` | `0` | character |  |
| `raidoptionisshown` | `1` | character |  |
| `raidoptionkeepgroupstogether` | `0` | character |  |
| `raidoptionlocked` | `lock` | character |  |
| `raidoptionshowborders` | `1` | character |  |
| `raidoptionsortmode` | `role` | character |  |
| `raidoutlineenginemode` | `0` |  |  |
| `raidparticledensity` | `100` |  |  |
| `raidparticlemtdensity` | `100` |  |  |
| `raidparticulatesenabled` | `1` |  |  |
| `raidpbrliquiddetail` | `0` |  |  |
| `raidprojectedtextures` | `0` |  |  |
| `raidreflectionmode` | `3` |  |  |
| `raidrefraction` | `0` |  |  |
| `raidrenderformat` | `2` |  |  |
| `raidrippledetail` | `2` |  |  |
| `raidsettingsenabled` | `0` |  |  |
| `raidshadowblendcascades` | `0` |  |  |
| `raidshadowmode` | `0` |  |  |
| `raidshadownumcascades` | `1` |  |  |
| `raidshadowrt` | `0` |  |  |
| `raidshadowsoft` | `0` |  |  |
| `raidshadowtexturesize` | `1024` |  |  |
| `raidspellclutter` | `2` |  |  |
| `raidssao` | `0` |  |  |
| `raidsunshafts` | `0` |  |  |
| `raidterrainloddist` | `400` |  |  |
| `raidterrainloddiv` | `768` |  |  |
| `raidterrainmiplevel` | `0` |  |  |
| `raidvolumefog` | `1` |  |  |
| `raidvolumefoglevel` | `3` |  |  |
| `raidwaterdetail` | `0` |  |  |
| `raidweatherdensity` | `2` |  |  |
| `raidwmoloddist` | `650` |  |  |
| `raidworldbasemip` | `0` |  |  |
| `reflectiondownscale` | `0` |  |  |
| `reflectionmode` | `3` |  |  |
| `refraction` | `0` |  |  |
| `reloaduionaspectchange` | `0` |  |  |
| `remotetexttospeech` | `0` | account |  |
| `remotetexttospeechvoice` | `1` | account |  |
| `renderformat` | `2` |  |  |
| `renderscale` | `0.675000` |  |  |
| `renderscaledowngradebackgroundminsize` | `720` |  |  |
| `renderscaledowngradeforegroundminsize` | `1080` |  |  |
| `replacemyplayerportrait` | `0` | account |  |
| `replaceotherplayerportraits` | `0` | account |  |
| `reputationscollapsed` | (empty) | character |  |
| `resamplealwayssharpen` | `0` |  |  |
| `resamplequality` | `3` |  |  |
| `resamplesharpness` | `0.2` |  |  |
| `resizeconstraints` | `1` |  |  |
| `restrictcalendarinvites` | `1` | account |  |
| `rippledetail` | `2` |  |  |
| `rotateminimap` | `0` | account |  |
| `runefadetime` | `0.2` |  |  |
| `runespentfadetime` | `0.1` |  |  |
| `runespentflashtime` | `0.15` |  |  |
| `sceneocclusionenable` | `1` |  |  |
| `screenedgeflash` | `1` | account |  |
| `screenshotformat` | `jpeg` |  |  |
| `screenshotquality` | `3` |  |  |
| `screenshotsizeoverride` | `0x0` |  |  |
| `scripterrors` | `0` | account |  |
| `scriptprofile` | `0` |  |  |
| `scriptwarnings` | `0` | account |  |
| `scrolltologquest` | `0` | character |  |
| `secondaryprofessionsfilter` | `1` | character |  |
| `secureabilitytoggle` | `1` | account |  |
| `seenageverificationrestrictionstate` | `0` | account | `locked` |
| `seenalliedraceunlocks` | `0` |  |  |
| `seenasiacharacterupgradepopup` | `0` | account | `secure` |
| `seencharacterupgradepopup` | `6` |  |  |
| `seenconfigurationwarnings` | `0` |  |  |
| `seenexpansiontrialpopup` | `6` |  |  |
| `seenlevelsquishpopup` | `0` |  |  |
| `seenpurchasableclasscapstone` | `0` | character |  |
| `seenregionalchatdisabled` | `0` | account | `locked` |
| `seentimerunningfirstloginpopup` | `0` |  |  |
| `serveralert` | `https://breaking-news.support.blizzard.com/service/wow-forever-client/live/us/en-US` |  | `readonly` |
| `servermessageeventlog` | `0` |  |  |
| `servicetypefilter` | `6` | account |  |
| `shadowblendcascades` | `0` |  |  |
| `shadowmode` | `0` |  |  |
| `shadownumcascades` | `1` |  |  |
| `shadowrt` | `0` |  |  |
| `shadowsoft` | `0` |  |  |
| `shadowtexturesize` | `1024` |  |  |
| `shakestrengthcamera` | `1.000000` | account |  |
| `shakestrengthui` | `1.000000` | account |  |
| `shipyardmissiontutorialareabuff` | `0` | character |  |
| `shipyardmissiontutorialblockade` | `0` | character |  |
| `shipyardmissiontutorialfirst` | `0` | character |  |
| `showallitemsintransmog` | `0` |  |  |
| `showallspellranks` | `0` | account |  |
| `showarenaenemycastbar` | `1` | character |  |
| `showarenaenemyframes` | `1` | character | `secure` |
| `showarenaenemypets` | `1` | character | `secure` |
| `showbattlefieldminimap` | `0` | character |  |
| `showbuilderfeedback` | `1` |  |  |
| `showcastablebuffs` | `0` | character |  |
| `showcreatecharacterrealmconfirmdialog` | `1` | account |  |
| `showcustomsetdetails` | `1` | character |  |
| `showdelveentrancesonmap` | `1` | character |  |
| `showdispeldebuffs` | `1` | character |  |
| `showdungeonentrancesonmap` | `1` | character |  |
| `showerrors` | `1` |  |  |
| `showfootprintparticles` | `1` |  |  |
| `showhonorasexperience` | `0` | character |  |
| `showingamenavigation` | `0` | account |  |
| `showkeyring` | `0` | account |  |
| `showloadingscreentips` | `1` |  |  |
| `showlootspam` | `1` | account |  |
| `showmaxlevelannouncements` | `1` | account |  |
| `shownpetutorials` | `1` | account |  |
| `showoutfitdetails` | `1` | character |  |
| `showpartypets` | `0` | character | `secure` |
| `showphotosensitivitywarning` | `-1` |  |  |
| `showpingsinchat` | `1` |  |  |
| `showpingsonraidframes` | `1` |  |  |
| `showquestdifficultycolor` | `1` | character |  |
| `showquestlevel` | `0` | character |  |
| `showquestobjectivesinlog` | `1` | character |  |
| `showquestunitcircles` | `1` | account |  |
| `showscreennarrationdialog` | `1` |  |  |
| `showspectatorteamcircles` | `1` |  |  |
| `showspenderfeedback` | `1` |  |  |
| `showswingtimer` | `0` | account |  |
| `showtamers` | `1` | character |  |
| `showtamerswq` | `1` | character |  |
| `showtargetcastbar` | `1` | account |  |
| `showtargetoftarget` | `0` | account | `secure` |
| `showtaxinodelearnedicon` | `0` |  |  |
| `showtempmaxhealthloss` | `1` | account |  |
| `showtimestamps` | `none` | account |  |
| `showtoastbroadcast` | `0` | account |  |
| `showtoastclubinvitation` | `1` | account |  |
| `showtoastconversation` | `1` | account |  |
| `showtoastfriendrequest` | `1` | account |  |
| `showtoastoffline` | `1` | account |  |
| `showtoastonline` | `1` | account |  |
| `showtoastwindow` | `1` | account |  |
| `showtokenframe` | `0` | character |  |
| `showtutorials` | `1` | account |  |
| `showvkeycastbar` | `1` | account |  |
| `showvkeycastbaronlyontarget` | `0` | character |  |
| `showvkeycastbarspellname` | `1` | character |  |
| `simd` | `-1` |  |  |
| `skiptutorialachievement` | `0` | account |  |
| `skycloudlod` | `0` |  |  |
| `slugopticalweight` | `0` |  |  |
| `smartnavigationcursoranchor` | `5` |  |  |
| `smartnavigationcursorappearance` | `2` |  |  |
| `smartnavigationcursorbuttonanchor` | `1` |  |  |
| `smartnavigationcursorfliphorizontal` | `0` |  |  |
| `smartnavigationcursorflipvertical` | `0` |  |  |
| `smartnavigationcursorrotationangle` | `0.000000` |  |  |
| `smartnavigationcursorscale` | `2.000000` |  |  |
| `smartnavigationscrollspeed` | `5000.000000` |  |  |
| `smoothunitphasing` | `1` |  |  |
| `smoothunitphasingactorpurgatorytimems` | `1500` |  |  |
| `smoothunitphasingalivetimeoutms` | `3500` |  |  |
| `smoothunitphasingdestroyedpurgatorytimems` | `750` |  |  |
| `smoothunitphasingdistthreshold` | `0.25` |  |  |
| `smoothunitphasingenablealive` | `1` |  |  |
| `smoothunitphasingunseenpurgatorytimems` | `1000` |  |  |
| `smoothunitphasingvehicleextratimeoutms` | `1000` |  |  |
| `softtargetenemy` | `1` | character | `secure` |
| `softtargetenemyarc` | `2` | character |  |
| `softtargetenemyrange` | `45.000000` | character | `secure` |
| `softtargetforce` | `1` |  | `secure` |
| `softtargetfriend` | `0` | character |  |
| `softtargetfriendarc` | `2` | character |  |
| `softtargetfriendrange` | `45.000000` | character |  |
| `softtargeticonenemy` | `0` | account |  |
| `softtargeticonfriend` | `0` | account |  |
| `softtargeticongameobject` | `0` | account |  |
| `softtargeticoninteract` | `1` | account |  |
| `softtargetinteract` | `1` | account | `secure` |
| `softtargetinteractarc` | `0` | account |  |
| `softtargetinteractiontutorialtotalinteractions` | `0` | account |  |
| `softtargetinteractonlyinrange` | `0` | account |  |
| `softtargetinteractrange` | `10.000000` | account | `secure` |
| `softtargetinteractrangeishard` | `0` | account |  |
| `softtargetlowpriorityicons` | `0` | account |  |
| `softtargetmatchlocked` | `1` |  |  |
| `softtargetnameplateenemy` | `1` | account |  |
| `softtargetnameplatefriend` | `0` | account |  |
| `softtargetnameplateinteract` | `0` | account |  |
| `softtargetnameplatesize` | `19` | account |  |
| `softtargettinginteractkeysound` | `0` | account |  |
| `softtargettooltipdurationms` | `2000` | account |  |
| `softtargettooltipenemy` | `0` | account |  |
| `softtargettooltipfriend` | `0` | account |  |
| `softtargettooltipinteract` | `0` | account |  |
| `softtargettooltiplocked` | `0` | account |  |
| `softtargetwithlocked` | `1` |  |  |
| `softtargetworldtextfardist` | `40.000000` | account |  |
| `softtargetworldtextneardist` | `4.000000` | account |  |
| `softtargetworldtextnearscale` | `1.000000` | account |  |
| `softtargetworldtextsize` | `32.000000` | account |  |
| `sortcharlistbylastactive` | `0` |  |  |
| `sortdiskreads` | `0` |  |  |
| `soulbindsactivatedtutorial` | (empty) | character |  |
| `soulbindslandingpagetutorial` | (empty) | character |  |
| `soulbindsviewedtutorial` | (empty) | character |  |
| `sound_allyplayerhighpassdspcutoff` |  |  |  |
| `sound_alternatelistener` | `1` |  |  |
| `sound_ambiencehighpassdspcutoff` |  |  |  |
| `sound_ambiencevolume` | `0.6` |  |  |
| `sound_dialogvolume` | `1.0` |  |  |
| `sound_dspbuffersize` | `0` |  |  |
| `sound_enableallsound` | `1` |  |  |
| `sound_enableambience` | `1` |  |  |
| `sound_enablearmorfoleysoundforothers` | `1` |  |  |
| `sound_enablearmorfoleysoundforself` | `1` |  |  |
| `sound_enabledialog` | `1` |  |  |
| `sound_enabledspeffects` | `1` |  |  |
| `sound_enableemotesounds` | `1` |  |  |
| `sound_enableencounterwarningssounds` | `1` |  |  |
| `sound_enableerrorspeech` | `1` |  |  |
| `sound_enablegameplaysfx` | `1` |  |  |
| `sound_enablemixmode2` | `0` |  |  |
| `sound_enablemusic` | `1` |  |  |
| `sound_enablepetbattlemusic` | `1` |  |  |
| `sound_enablepetsounds` | `1` |  |  |
| `sound_enablepingsounds` | `1` |  |  |
| `sound_enablepositionallowpassfilter` | `1` |  |  |
| `sound_enablereverb` | `1` |  |  |
| `sound_enablesfx` | `1` |  |  |
| `sound_enablesoundwhengameisinbg` | `1` |  |  |
| `sound_encounterwarningsvolume` | `1.000000` |  |  |
| `sound_enemyplayerhighpassdspcutoff` |  |  |  |
| `sound_gameplaysfx` | `1.000000` |  |  |
| `sound_listeneratcharacter` | `1` |  |  |
| `sound_mastervolume` | `1.0` |  |  |
| `sound_maxcacheablesizeinbytes` | `174762` |  |  |
| `sound_maxcachesizeinbytes` | `134217728` |  |  |
| `sound_musicvolume` | `0.4` |  |  |
| `sound_npchighpassdspcutoff` |  |  |  |
| `sound_numchannels` | `64` |  |  |
| `sound_outputdriverindex` | `0` |  |  |
| `sound_outputdrivername` | `Primary Sound Driver` |  |  |
| `sound_outputsamplerate` | `44100` |  |  |
| `sound_pingvolume` | `1.0` |  |  |
| `sound_sfxvolume` | `1.0` |  |  |
| `sound_voicechatinputdriverindex` | `0` |  |  |
| `sound_voicechatinputdrivername` | `Primary Sound Capture Driver` |  |  |
| `sound_voicechatoutputdriverindex` | `0` |  |  |
| `sound_voicechatoutputdrivername` | `Primary Sound Driver` |  |  |
| `sound_zonemusicnodelay` | `0` |  |  |
| `soundperf_variationcap` | `32` |  |  |
| `spawnregion` | `0` |  |  |
| `specular` | `1` |  |  |
| `speechtotext` | `0` | account |  |
| `spellactivationoverlayopacity` | `0.650000` | account |  |
| `spellbookhideflyouts` | `1` | account |  |
| `spellbookhidepassives` | `0` | account |  |
| `spellbookminimize` | `1` | account |  |
| `spellclutter` | `4` |  |  |
| `spellcooldowndebugger` | `0` |  |  |
| `spelldiminishpvpenemiesenabled` | `1` | character |  |
| `spelldiminishpvponlytriggerablebyme` | `0` | character |  |
| `spelleventlog` | `0` |  |  |
| `spelloverrides` | `0` |  |  |
| `spellqueuewindow` | `400` | account |  |
| `spellscripteventlog` | `0` |  |  |
| `spelltargeting` | `0` |  |  |
| `spellvisualdensityfiltersetting` | `4` |  |  |
| `spellvisuals` | `0` |  |  |
| `splineopt` | `1` |  |  |
| `ssao` | `0` |  |  |
| `ssaomagicnormals` | `1` |  |  |
| `ssaomagicthresholdhigh` | `50` |  |  |
| `ssaomagicthresholdlow` | `25` |  |  |
| `statustext` | `0` | account |  |
| `statustextdisplay` | `NONE` | account |  |
| `stopautoattackontargetchange` | `0` | character |  |
| `streamingcameralookaheadtime` | `2000` |  |  |
| `streamingcameramaxradius` | `250` |  |  |
| `streamingcameraradius` | `100` |  |  |
| `streamstatusmessage` | `1` | account |  |
| `sunshafts` | `0` |  |  |
| `supertrackerdist` | `0.750000` | account |  |
| `suppresscpumicrocodechecks` | `0` |  |  |
| `synchronizebindings` | `1` |  |  |
| `synchronizechatframes` | `1` |  |  |
| `synchronizeconfig` | `1` |  |  |
| `taintlog` | `0` |  |  |
| `taintlogobjectsecrets` | `0` |  |  |
| `talentpointsspent` | `0` | account |  |
| `targetautoenemy` | `1` | character |  |
| `targetautofriend` | `1` | character |  |
| `targetautolock` | `1` | character |  |
| `targetenemyattacker` | `1` | character |  |
| `targetfps` | `60` |  |  |
| `targethighlightalwaysshown` | `1` | account |  |
| `targetnearestusenew` | `1` |  |  |
| `targetprioritycombatlock` | `1` |  |  |
| `targetprioritycombatlockcontextualrelaxation` | `1` |  |  |
| `targetprioritycombatlockhighlight` | `0` |  |  |
| `targetprioritypvp` | `1` |  |  |
| `telemetrywowlabspackage` | `Blizzard.Telemetry.Wow_Camelot` |  |  |
| `telemetrywowpackage` | `Blizzard.Telemetry.Wow_Camelot` |  |  |
| `teleportmaxnoloaddist` | `200` |  |  |
| `terrainloddist` | `400` |  |  |
| `terrainloddiv` | `768` |  |  |
| `terrainmiplevel` | `0` |  |  |
| `test_cameradynamicpitch` | `0.000000` |  |  |
| `test_cameradynamicpitchbasefovpad` | `0.400000` |  |  |
| `test_cameradynamicpitchbasefovpaddownscale` | `0.250000` |  |  |
| `test_cameradynamicpitchbasefovpadflying` | `0.750000` |  |  |
| `test_cameradynamicpitchsmartpivotcutoffdist` | `10.000000` |  |  |
| `test_cameraheadmovementdeadzone` | `0.015000` |  |  |
| `test_cameraheadmovementfirstpersondamprate` | `20.000000` |  |  |
| `test_cameraheadmovementmovingdamprate` | `10.000000` |  |  |
| `test_cameraheadmovementmovingstrength` | `0.500000` |  |  |
| `test_cameraheadmovementrangescale` | `5.000000` |  |  |
| `test_cameraheadmovementstandingdamprate` | `10.000000` |  |  |
| `test_cameraheadmovementstandingstrength` | `0.300000` |  |  |
| `test_cameraheadmovementstrength` | `0.000000` |  |  |
| `test_cameraovershoulder` | `0.000000` |  |  |
| `test_cameratargetfocusenemyenable` | `0` |  |  |
| `test_cameratargetfocusenemystrengthpitch` | `0.400000` |  |  |
| `test_cameratargetfocusenemystrengthyaw` | `0.500000` |  |  |
| `test_cameratargetfocusinteractenable` | `0` |  |  |
| `test_cameratargetfocusinteractstrengthpitch` | `0.750000` |  |  |
| `test_cameratargetfocusinteractstrengthyaw` | `1.000000` |  |  |
| `textlocale` | (empty) |  |  |
| `texttospeech` | `0` | account |  |
| `textureerrorcolors` | `1` |  |  |
| `texturefilteringmode` | `5` |  |  |
| `threadpoollimithp` | `6` |  |  |
| `threadpoollimitlp` | `6` |  |  |
| `threadpoollimitmp` | `6` |  |  |
| `threadpoolperthreadallocator` | `1` |  |  |
| `threatplaysounds` | `1` | account |  |
| `threatshownumeric` | `0` | account |  |
| `threatwarning` | `3` | character |  |
| `threatworldtext` | `1` | account |  |
| `timemgralarmenabled` | `0` | account |  |
| `timemgralarmmessage` | (empty) | account |  |
| `timemgralarmtime` | `0` | account |  |
| `timemgruselocaltime` | `0` | account |  |
| `timemgrusemilitarytime` | `0` | account |  |
| `titlebarshortname` | `0` |  |  |
| `titlebarshowaccountname` | `0` |  |  |
| `titlebarshowbuildinfo` | `0` |  |  |
| `titlebarshowcharactername` | `0` |  |  |
| `titlebarshowconfigname` | `0` |  |  |
| `titlebarshowgxinfo` | `0` |  |  |
| `titlebarshowpid` | `0` |  |  |
| `titlebarshowrealmname` | `0` |  |  |
| `toastduration` | `4` | account |  |
| `tooltippointsshowminandmax` | `1` |  |  |
| `tooltipshowauracasternames` | `0` | account |  |
| `tooltipshowauraspellids` | `0` | account |  |
| `toyboxcollectedfilters` | `0` | account | `locked` |
| `toyboxexpansionfilters` | `0` | account | `locked` |
| `toyboxsourcefilters` | `0` | account | `locked` |
| `trackedachievements` | (empty) | character | `locked` |
| `trackedinitiativetasks` | (empty) | character | `locked` |
| `trackedperksactivities` | (empty) | character | `locked` |
| `trackedprofessionrecipes` | (empty) | character | `locked` |
| `trackedprofessionrecraftrecipes` | (empty) | character | `locked` |
| `trackedquests` | (empty) | character | `locked` |
| `trackedworldquests` | (empty) | character | `locked` |
| `transmogcurrentspeconly` | `0` | character |  |
| `transmogdebug` | `0` | account |  |
| `transmoghideignoredslots` | `0` | account |  |
| `transmogpreviewedweapontoggle` | `0` | account |  |
| `transmogrifysetsfilters` | `0` | account | `locked` |
| `transmogrifyshowcollected` | `1` | account | `locked` |
| `transmogrifyshowuncollected` | `0` | account | `locked` |
| `transmogrifysourcefilters` | `0` | account | `locked` |
| `transmogshowid` | `0` | account |  |
| `turnspeed` | `180.000000` |  | `secure` |
| `ubertooltips` | `1` | account |  |
| `uiscale` | `1.000000` |  | `secure` |
| `uiscalemultiplier` | `-1.000000` |  | `secure` |
| `unitclutter` | `1` |  |  |
| `unitclutterinstancesonly` | `1` |  |  |
| `unitclutterplayerthreshold` | `9` |  |  |
| `unitentercombatlog` | `0` |  |  |
| `unitfacingplayerdeadzonedeg` | `60` |  |  |
| `unitnameenemyguardianname` | `1` | account |  |
| `unitnameenemyminionname` | `1` | account |  |
| `unitnameenemypetname` | `1` | account |  |
| `unitnameenemyplayername` | `1` | account |  |
| `unitnameenemytotemname` | `1` | account |  |
| `unitnamefocused` | `1` | account |  |
| `unitnameforcehideminus` | `0` | account |  |
| `unitnamefriendlyguardianname` | `1` | account |  |
| `unitnamefriendlyminionname` | `1` | account |  |
| `unitnamefriendlypetname` | `1` | account |  |
| `unitnamefriendlyplayername` | `1` | account |  |
| `unitnamefriendlyspecialnpcname` | `1` | account |  |
| `unitnamefriendlytotemname` | `1` | account |  |
| `unitnameguildtitle` | `1` | account |  |
| `unitnamehostlenpc` | `1` | account |  |
| `unitnameinteractivenpc` | `1` | account |  |
| `unitnamenoncombatcreaturename` | `0` | account |  |
| `unitnamenpc` | `0` | account |  |
| `unitnameown` | `0` | account |  |
| `unitnameplayerguild` | `1` | account |  |
| `unitnameplayerpvptitle` | `1` | account |  |
| `unitslookatplayers` | `1` |  |  |
| `unitsurnameown` | `1` | account |  |
| `unitvisibility` | `0` |  |  |
| `unlockedmajorfactions` | (empty) | character | `locked` |
| `usebleep` | `0` |  |  |
| `usecommentatorselectioncircles` | `1` |  |  |
| `usehdrbrightness` | `0` |  |  |
| `usehdrpeakbrightness` | `0` |  |  |
| `usehighrestextures` | `1` |  |  |
| `useipv6` | `0` |  |  |
| `usekeyheldspellerrorpolltime` | `500` | account | `locked` |
| `usemaxfps` | `0` |  |  |
| `usemaxfpsbk` | `1` |  |  |
| `userfontscale` | `1.000000` |  |  |
| `userfontscaleglue` | `1.390000` |  |  |
| `useslug` | `1` |  |  |
| `usetargetfps` | `1` |  |  |
| `useuiscale` | `0` |  | `secure` |
| `validateframexml` | `1` |  |  |
| `verbosespellscripteventlog` | `0` |  |  |
| `videooptionsversion` | `0` |  |  |
| `videooptionsversiondefault` | `0` |  |  |
| `violencelevel` | `2` | account |  |
| `voicechatmastervolumescale` | `1` |  |  |
| `voicecommunicationmode` | `0` | account | `locked` |
| `voiceenablewhengameisinbg` | `1` |  |  |
| `voiceinputdevice` | (empty) |  | `locked` |
| `voiceinputvolume` | `50` |  | `locked` |
| `voiceoutputdevice` | (empty) |  | `locked` |
| `voiceoutputvolume` | `50` |  | `locked` |
| `voiceprovider` | `0` |  |  |
| `voiceproxyeventlog` | `0` |  |  |
| `voicepushtotalkkeybind` | `LMETA` |  | `locked` |
| `voiceselfdeafened` | `0` |  |  |
| `voiceselfmuted` | `0` |  |  |
| `voiceusediscordsettings` | `0` |  |  |
| `voicevadsensitivity` | `43` |  | `locked` |
| `volumefog` | `1` |  |  |
| `volumefoginterior` | `1` |  |  |
| `volumefoglevel` | `3` |  |  |
| `vrsparticles` |  |  |  |
| `vrsvalar` | `0` |  |  |
| `vrsvalargpumode` | `0` |  |  |
| `vrsworldgeo` |  |  |  |
| `vsync` | `1` |  |  |
| `walkablesurfacesvalidationlog` | `0` |  |  |
| `wardrobesetsfilters` | `0` | account | `locked` |
| `wardrobeshowallfactions` | `0` | character |  |
| `wardrobeshowallraces` | `0` | character |  |
| `wardrobeshowcollected` | `1` | account | `locked` |
| `wardrobeshowuncollected` | `0` | account | `locked` |
| `wardrobesourcefilters` | `0` | account | `locked` |
| `waterdetail` | `0` |  |  |
| `weatherdensity` | `2` |  |  |
| `webchallengeurltimeout` | `60` |  |  |
| `whispermode` | `inline` | account |  |
| `wholechatwindowclickable` | `1` | account |  |
| `wmodoodaddist` | `2000` |  |  |
| `wmoloddist` | `300` |  |  |
| `wmoloddistscale` | `1.0` |  |  |
| `wmoportalfadescale` | `1000` |  |  |
| `wmoportalinteriorfade` | `1` |  |  |
| `worldactionslog` | `0` |  |  |
| `worldbasemip` | `0` |  |  |
| `worldintersectmaxjobs` | `32` |  |  |
| `worldloadsort` | `1` |  |  |
| `worldmapshowcursorcoords` | `1` | account |  |
| `worldmapshowplayercoords` | `1` | account |  |
| `worldpreloadhighrestextures` | `1` |  |  |
| `worldpreloadnoncritical` | `2` |  |  |
| `worldpreloadnoncriticaltimeout` | `45` |  |  |
| `worldpreloadsort` | `1` |  |  |
| `worldquestfilteranima` | `1` | character |  |
| `worldquestfilterartifactpower` | `1` | character |  |
| `worldquestfilterequipment` | `1` | character |  |
| `worldquestfiltergold` | `1` | character |  |
| `worldquestfilterprofessionmaterials` | `1` | character |  |
| `worldquestfilterreputation` | `1` | character |  |
| `worldquestfilterresources` | `1` | character |  |
| `worldtextcritscreeny_v2` | `0.0` |  |  |
| `worldtextgravity_v2` | `0.500000` |  |  |
| `worldtextminalpha_v2` | `0.500000` |  |  |
| `worldtextminsize` | `0.000000` | account |  |
| `worldtextnonrandomz_v2` | `2.0` |  |  |
| `worldtextrampduration_v2` | `1.000000` |  |  |
| `worldtextramppow_v2` | `1.900000` |  |  |
| `worldtextramppowcrit_v2` | `8.000000` |  |  |
| `worldtextrandomxy_v2` | `0.0` |  |  |
| `worldtextrandomzmax_v2` | `1.5` |  |  |
| `worldtextrandomzmin_v2` | `0.8` |  |  |
| `worldtextscale_v2` | `1.000000` |  |  |
| `worldtextscreeny_v2` | `0.0` |  |  |
| `worldtextstartposrandomness_v2` | `1.0` |  |  |
| `worldviewcullmaxjobs` | `32` |  |  |
| `xpbartext` | `0` | account |  |

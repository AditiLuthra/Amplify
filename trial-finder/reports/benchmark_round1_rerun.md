# Benchmark: cheap tier (Haiku) vs strong tier (Sonnet)

27 unseen recruiting / not-yet-recruiting non-cancer trials across 36 condition searches (seed in data/benchmark/pool.json). Same prompt and schema for both models. No routing or escalation here: both tiers write every card, then the checks run on both.

**How to review:** for each trial read the two cards, then fill in the verdict line. You do not need to read the flags first; they are there to compare against your own judgment.

## Summary (automatic)

| Measure | Count |
|---|---|
| same category label | 27 / 27 |
| same top-level category | 27 / 27 |
| cheap: hard flags | 3 / 27 |
| cheap: AI-check issues | 12 / 27 |
| strong: hard flags | 5 / 27 |
| strong: AI-check issues | 17 / 27 |
| Haiku card passes all checks | 14 / 27 |
| routed cheap | 19 / 27 |
| routed cheap and Haiku passes | 10 / 27 |
| routed strong | 8 / 27 |
| routed strong and Haiku passes | 4 / 27 |

Cost for this run (list prices, no batch discount; cache-write price assumed): Haiku cards $0.016, Sonnet cards $0.133, AI checks $0.022. Per card: Haiku $0.0006, Sonnet $0.0049. Part of each total is the one-off cost of writing the shared prompt to the cache.

## NCT06341517

**You flagged:** Don't say apathy/motivation is hard to treat unless the record says so; Sonnet was clearer.  
**Registry title:** Brain Circuitry Therapeutics for Schizophrenia  
**Conditions:** Schizophrenia; Psychosis  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Procedure |
| short_title | Non-invasive brain stimulation of the cerebellum to reduce apathy in schizophrenia | Non-invasive magnetic stimulation of the cerebellum for negative symptoms of schizophrenia |
| goal | Investigate whether non-invasive stimulation of the cerebellum can improve apathy, or loss of motivation, in people with schizophrenia. | Investigate whether magnetic stimulation of the cerebellum, a part of the brain at the back of the head, can reduce apathy in people with schizophrenia. |
| description | Apathy, a lack of motivation and interest, is one of the negative symptoms of schizophrenia. This trial explores whether a non-invasive form of brain stimulation aimed at the cerebellum, the part of the brain at the back of the head that helps coordinate movement, can reduce apathy, and researchers hope it could offer a new way to address these symptoms. | People with schizophrenia can have negative symptoms, such as apathy, which is a loss of motivation and interest in daily activities. Researchers hope that gentle, non-invasive stimulation of the cerebellum could help ease these symptoms. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | exaggerated_innovation: researchers hope it could offer a new way to address these symptoms |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07795554

**You flagged:** Sonnet title better; Haiku explained the reduce-cravings idea; Sonnet description flowed better.  
**Registry title:** The Safety and Effectiveness of dTMS for Reducing Antipsychotic-induced Weight Gain  
**Conditions:** Schizophrenia Spectrum, Schizophrenia, Antipsychotic Induced Weight Gain  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure - Transcranial magnetic stimulation (TMS) | Procedure - Transcranial magnetic stimulation (TMS) |
| short_title | Accelerated magnetic brain stimulation to reduce weight gain from antipsychotic medicine in schizophrenia | Magnetic brain stimulation to reduce weight gain caused by antipsychotic medicine in schizophrenia |
| goal | Determine whether accelerated magnetic brain stimulation can reduce weight gain caused by antipsychotic medicines in people with schizophrenia. | Investigate whether magnetic brain stimulation can reduce weight gain caused by antipsychotic medicines in people with schizophrenia. |
| description | Weight gain is a common side effect of antipsychotic medicines used to treat schizophrenia, and there are currently no proven treatments for it. Researchers hope that repeated daily sessions of magnetic brain stimulation, given after food cravings are triggered, could help reduce this weight gain. | Weight gain is a common side effect of antipsychotic medicines in people with schizophrenia, and the record states there are no effective treatments for it so far. Researchers hope that several short sessions of magnetic stimulation per day, given after food cravings are triggered, could help reduce this weight gain. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06780046

**You flagged:** The word 'die' feels extreme.  
**Registry title:** Study That Will Evaluate the Brazilian Population With COPD.  
**Conditions:** COPD (Chronic Obstructive Pulmonary Disease)  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Following severe COPD patients in Brazil to track hospitalizations, flare-ups and deaths | Following Brazilian adults with severe COPD to track hospital stays, flare-ups and deaths |
| goal | Understand how severe and very severe COPD progresses in Brazilian adults by following patients over time and tracking hospitalizations, flare-ups and deaths. | Understand how often adults in Brazil with severe or very severe COPD are hospitalized, have flare-ups, or die over time. |
| description | COPD becomes more serious when flare-ups happen, and these can lead to complications and deaths. Brazil has no national data on people with severe and very severe COPD, and researchers want to learn more about this group, which they will follow over time at participating hospitals. | COPD is a long-term lung disease, and more severe disease is linked to more flare-ups, complications and deaths, but there is no national data on this group in Brazil. Researchers will follow patients at taking part hospitals to learn what happens to them over time. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | uses_die* (die) |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07114120

**You flagged:** Herbal capsules: should be Supplement, not Medicine.  
**Registry title:** Clinical Study on the Treatment of Stable Bronchiectasis With Bailing Capsules Combined With Guben Kechuan Granules  
**Conditions:** Bronchiectasis, COPD  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Supplement - Herbal medicine | Supplement - Herbal medicine |
| short_title | Traditional Chinese herbal capsules and granules to reduce flare-ups in stable bronchiectasis | Two traditional Chinese herbal medicines for adults with stable bronchiectasis |
| goal | Investigate whether two traditional Chinese herbal medicines, taken together, can reduce flare-ups in adults with stable bronchiectasis. | Investigate whether two traditional Chinese herbal medicines taken together can reduce flare-ups in adults with stable bronchiectasis. |
| description | Bronchiectasis is a long-term lung condition, and the number of sudden worsening episodes, called acute exacerbations, is a key measure of how patients are doing. Bailing Capsules and Guben Kechuan Granules are traditional Chinese herbal medicines taken by mouth, and researchers hope adding them to standard Western treatment could help lower these flare-ups while also checking their safety. | Bronchiectasis is a lung condition in which flare-ups can worsen symptoms. Bailing capsules and Guben Kechuan granules are traditional Chinese herbal medicines taken by mouth. Researchers hope that adding them to standard treatment could mean fewer flare-ups. |
| Haiku automatic flags (* = would escalate) | supplement_category_without_supplement_type | |
| Haiku AI check | misleading_category: category_label: "Supplement - Herbal medicine" |  |
| Sonnet automatic flags | | supplement_category_without_supplement_type |
| Sonnet AI check |  | misleading_category: "category_label": "Supplement - Herbal medicine" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07451093

**You flagged:** No category fit; now Observational study.  
**Registry title:** Epileptiform Potential of Fully Immersive Virtual Reality  
**Conditions:** Epilepsy, Seizure  
**Routing decision:** cheap (score 3): default cheap tier (score 3 < 4); 3 interventions; population spans children and adults

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Virtual reality headsets and seizure risk in people with epilepsy | Brain activity in people with epilepsy while using a virtual reality headset |
| goal | Determine whether using a virtual reality headset, especially with hand controllers, increases seizure risk in people with epilepsy. | Determine whether using a virtual reality headset, with or without hand controls, raises the risk of seizure-related brain activity in people with epilepsy. |
| description | It is not yet clear whether wearing a virtual reality headset could raise the risk of seizures in people with epilepsy. Researchers will record brain electrical activity (EEG) during headset use and measure changes in abnormal brain wave spikes that occur between seizures, to learn whether hand controllers make a difference. | Virtual reality is becoming more common, but it is not clear whether it is safe for people with epilepsy. Researchers will record brain activity with EEG, a test using sensors on the scalp, while participants wear a headset, to learn whether it triggers abnormal brain signals linked to seizures. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | misleading_category: "category_label": "Observational study" |  |
| Sonnet automatic flags | | claims_condition_is_common* (common) |
| Sonnet AI check |  | misleading_category: "category_label": "Observational study", unsupported_claim: "Virtual reality is becoming more common, but it is not clear whether it is safe for peopl |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06647069

**You flagged:** 'Current treatments do not work for everyone' is unsupported; Sonnet clearer otherwise.  
**Registry title:** A Study to Evaluate the Safety and Activity of SAR448501/DR-0201 in Patients With Autoimmune Rheumatic Diseases  
**Conditions:** Systemic Lupus Erythematosus (SLE), Rheumatoid Arthritis (RA)  
**Routing decision:** strong (score 5): complex mechanism: bispecific; complex design: basket; early or combined phase (safety vs effectiveness framing)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Immunotherapy | Medicine - Immunotherapy |
| short_title | Bispecific antibody SAR448501 to test safety in lupus and rheumatoid arthritis | New antibody medicine for adults with lupus or rheumatoid arthritis |
| goal | Investigate whether a bispecific antibody called SAR448501 is safe and shows early activity in people with lupus or rheumatoid arthritis. | Evaluate whether a new antibody medicine is safe and can help adults with lupus or rheumatoid arthritis. |
| description | Autoimmune rheumatic diseases such as lupus and rheumatoid arthritis occur when the immune system attacks the body's own tissues. Researchers hope this new antibody medicine, which is designed to target immune cells involved in these diseases, could help identify a dose that is both safe and useful for patients. | Lupus and rheumatoid arthritis are autoimmune diseases, in which the body's immune system attacks its own tissues. Researchers hope this new antibody medicine, which is designed to act on the immune system, could one day help people with these conditions. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | phase_confusion: Evaluate whether a new antibody medicine is safe and can help adults with lupus or rheumat |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06350110

**You flagged:** Sonnet description not grammatical but clearer, more beginner level.  
**Registry title:** Fourth-gen CAR T Cells Targeting BCMA/CD19 for Refractory Systemic Lupus Erythematosus (SLE)  
**Conditions:** Systemic Lupus Erythematosus, Lupus Nephritis, Autoimmune Diseases, Anti-Neutrophil Cytoplasmic Antibody-Associated Vasculitis  
**Routing decision:** strong (score 4): complex mechanism: car t, car-t, cell therap; early or combined phase (safety vs effectiveness framing); 9 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Cell therapy | Medicine - Cell therapy |
| short_title | Immune cells modified to target lupus that has not responded to other treatment | Engineered immune cells (CAR T cells) for lupus and related autoimmune diseases that have not improved with treatment |
| goal | Evaluate whether an infusion of modified immune cells is safe and tolerable for adults with lupus that has not responded to or has returned after other treatment. | Evaluate whether engineered immune cells that target two markers on immune cells are safe for adults with hard-to-treat lupus. |
| description | Lupus that does not respond to standard treatment or comes back after treatment can be difficult to control. This trial uses immune cells modified in the lab to recognize two targets, BCMA and CD19, and first checks how safe and tolerable the infusion is. Researchers hope this approach could eventually offer a new option for people with this kind of lupus. | Some people with lupus and related autoimmune diseases continue to have active disease even after other treatments. Researchers hope that engineered immune cells, given after a short course of chemotherapy, could one day offer a new option for these patients.</br> |
| Haiku automatic flags (* = would escalate) | claims_about_existing_treatments* (standard treatment or comes back after treatment can be difficult) | |
| Haiku AI check | unsupported_claim: Lupus that does not respond to standard treatment or comes back after treatment can be dif |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06849128

**You flagged:** 'Thinking training program' is weird wording.  
**Registry title:** NeuroReAlign Therapy for Cognitive Rehabilitation in Patients with Stroke  
**Conditions:** Stroke  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Therapy |
| short_title | Movement, sensory and brain training therapy for thinking problems after stroke | A combined movement, sensory and thinking exercise program for thinking skills after stroke |
| goal | Determine whether a combined movement, sensory and brain training therapy improves thinking skills more than standard brain training in people with stroke. | Determine whether a combined movement, sensory and brain exercise program improves thinking skills in stroke survivors more than standard cognitive training. |
| description | Stroke survivors may have difficulty with thinking skills such as memory and attention, and conventional cognitive training uses structured exercises to address these. Researchers hope a therapy that combines movement, sensory stimulation and brain training could improve thinking abilities beyond what conventional brain training offers. | Some stroke survivors have lasting problems with memory, attention and thinking long after their stroke. Researchers hope a program that combines movement training, sensory stimulation and mental exercises could help improve thinking skills in people living with the effects of stroke. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07389473

**You flagged:** Neither easy to understand; Sonnet keeps making unsupported claims; Haiku got the goal / why wrong-ish.  
**Registry title:** Evaluate the Effects of Long-term Use of Psychotropic Medications on Eye Movement Patterns With the Gaize Device  
**Conditions:** ADHD, Depression Disorders, Mood Disorders, Anxiety Disorder Generalized  
**Routing decision:** strong (score 4): conflicting source information: registered observational but lists a drug/device/procedure intervention; 5 conditions; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Eye movement patterns measured in adults on long-term psychiatric medication | Eye movement patterns in adults taking long-term psychiatric medication, measured with a virtual reality eye device |
| goal | Determine whether an eye-tracking device can detect eye movement patterns linked to long-term use of psychiatric medicines in adults. | Determine whether an eye-tracking device can detect eye movement patterns linked to long-term use of psychiatric medicines in adults. |
| description | People with ADHD, depression, anxiety or bipolar disorder may take psychiatric medicines for long periods. This observational study will record eye movements of people taking these medicines during a virtual-reality task using standard Drug Recognition Expert checks, which are set procedures used to recognize drug effects. Researchers want to learn whether the eye-tracking device can pick up patterns that point to this medication use. | Psychiatric medicines taken as prescribed may change how the eyes move, but this is not easily measured. Researchers will record eye movements in adults who have taken prescribed psychiatric medicine for a while, using a virtual environment, to learn whether the device can pick up these patterns. No treatment is given in this study.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | effect_without_hope_framing |
| Sonnet AI check |  | unsupported_claim: but this is not easily measured |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07795125

**You flagged:** Haiku description not overstated; Sonnet title and goal clearer.  
**Registry title:** Rimegepant For Endometriosis Pain  
**Conditions:** Endometriosis, Endometriosis-related Pain  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Rimegepant capsule to ease pelvic and period pain in women with endometriosis | Rimegepant capsules for pain caused by endometriosis in women |
| goal | Determine whether the oral capsule rimegepant can reduce pelvic and menstrual pain in women with endometriosis. | Investigate whether rimegepant, a pill taken by mouth, can reduce pelvic and period pain in women with endometriosis. |
| description | Endometriosis can cause ongoing pelvic pain and painful periods, which affect daily life for women who have the condition. Researchers hope that rimegepant, taken as a capsule, could reduce this pain and offer a new option for patients. | Endometriosis can cause ongoing pelvic pain and painful periods. Researchers hope rimegepant, a medicine already used for another pain condition, could help ease this pain. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | exaggerated_innovation: Researchers hope that rimegepant, taken as a capsule, could reduce this pain and offer a n |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: a medicine already used for another pain condition |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07144904

**You flagged:** Dye used during a surgery patients are already having: Procedure; check 'scar-like tissue'.  
**Registry title:** Assessing the Efficacy of Indocyanine Green for Ureter Identification During Robot-Assisted Surgery in Advanced-Stage Endometriosis  
**Conditions:** Indocyanine Green (ICG), Robotic Surgical Procedure, Deep Infiltrating Endometriosis (DIE), Endometriosis Pelvic  
**Routing decision:** strong (score 4): 2 interventions of different kinds; ambiguous patient experience: medicinal + operative; 9 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Procedure |
| short_title | Indocyanine green dye to help locate ureters during robotic surgery for advanced endometriosis | Glowing dye to locate the ureter during robotic surgery for advanced endometriosis |
| goal | Determine whether a fluorescent dye can help surgeons identify the ureters during robot-assisted endometriosis surgery. | Determine whether a glowing dye placed in the ureter can shorten surgery and help avoid ureter injury in women with advanced endometriosis. |
| description | Advanced endometriosis can make surgery complicated because the ureters, the tubes that carry urine from the kidneys to the bladder, can be hard to see and must be carefully protected. Researchers hope that using a fluorescent dye to make the ureters easier to see may help shorten surgery and reduce the risk of ureteral injury for people already having robotic surgery for advanced endometriosis. | During endometriosis surgery, surgeons must find the ureter, the tube carrying urine from the kidney to the bladder, so it is not harmed. People already having this robotic surgery take part, and researchers hope a dye that glows under a special camera could make the ureter easier to see during the operation. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | misleading_category: "category_label": "Procedure", objective_misrepresented: "goal": "Determine whether a fluorescent dye can help surgeons identify the ureters during |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | misleading_category: "category_label": "Procedure" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07055113

**You flagged:** Compares one-on-one vs group virtual PT, not home vs usual care.  
**Registry title:** Adapting Rehabilitation Delivery for Maximum Impact at Home-2 (ReDI-2)  
**Conditions:** Knee Osteoarthritis, Hip Osteoarthritis  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy - Physical therapy | Therapy - Physical therapy |
| short_title | Virtual physical therapy at home for rural adults with hip or knee arthritis | Virtual physical therapy at home, one-on-one or in groups, for rural adults with hip or knee arthritis |
| goal | Compare individual and group-based virtual physical therapy delivered at home for people with hip or knee arthritis, measuring how actively patients manage their condition. | Compare one-on-one and group virtual physical therapy delivered at home for people in rural areas with hip or knee arthritis. |
| description | People in rural areas with hip or knee arthritis can have difficulty getting physical therapy close to home, and arthritis can make daily activities hard. Researchers hope that physical therapy delivered by video in patients' own homes could make this care easier to reach for people who cannot travel to a clinic. | People in rural areas with hip or knee arthritis can have trouble getting physical therapy close to home, and arthritis can make daily activities and staying active harder. Researchers hope video-based physical therapy at home could make care easier to reach and help people take a more active role in managing their arthritis. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | short_title_length* (19 words) |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07780890

**You flagged:** Sonnet better, but these are not common eye conditions.  
**Registry title:** A Study to Assess Brillouin Hydration Mapping for the Evaluation of Ocular Tissues and Diseases  
**Conditions:** Fuchs Endothelial Corneal Dysfunction, Open Angle Glaucoma (OAG), Dry Eye Disease (DED), Keratoconus  
**Routing decision:** cheap (score 1): default cheap tier (score 1 < 4); 5 conditions; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Diagnostic research - Imaging | Diagnostic research - Imaging |
| short_title | Developing a light-based eye scan to measure tissue hydration in eye conditions | Developing a light-based eye scan to measure cornea and eye tissue hydration |
| goal | Develop a light-based microscope to measure water content and stiffness of eye tissues in people with eye conditions. | Evaluate whether a Brillouin microscope can safely measure the stiffness and water content of eye tissues in people with eye conditions. |
| description | Water content and stiffness of eye tissues may matter in conditions such as glaucoma, dry eye disease, keratoconus, Fuchs endothelial corneal dysfunction and after LASIK surgery. Researchers hope this light-based microscope could offer a way to measure these properties in the living eye. | Doctors have limited ways to measure the stiffness and water content of eye tissues in living patients. Researchers hope this light-based scanning tool could become a new way to study eye conditions such as Fuchs corneal dysfunction, glaucoma, dry eye and keratoconus. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: Doctors have limited ways to measure the stiffness and water content of eye tissues in liv |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT05786196

**You flagged:** Haiku used 'Procedure' as a subcategory of Surgery; canaloplasty is eye surgery.  
**Registry title:** Multicenter Glaucoma Study Investigating Standalone Canaloplasty  
**Conditions:** Primary Open Angle Glaucoma  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Surgery | Surgery |
| short_title | Comparing two devices for a standalone eye surgery to lower pressure in glaucoma | Two devices for canaloplasty eye surgery in mild to moderate open-angle glaucoma |
| goal | Compare two surgical devices for canaloplasty to determine which better lowers eye pressure in mild to moderate glaucoma. | Compare two devices used in canaloplasty eye surgery for lowering eye pressure in people with mild to moderate open-angle glaucoma. |
| description | Primary open-angle glaucoma is a long-term eye condition linked to pressure inside the eye, called intraocular pressure. Canaloplasty is an operation that opens the eye's natural drainage channel to lower this pressure. Researchers hope this comparison of two canaloplasty devices, used alone without other treatment, could help show how well each one lowers eye pressure. | Glaucoma can damage the eye when pressure inside it stays too high, and many people rely on eye drops to control it. Researchers hope this study shows how well each device lowers eye pressure without the need for medication. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: many people rely on eye drops to control it |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07369713

**You flagged:** Odd to mention surgery as an option for depression.  
**Registry title:** Efficacy and Safety of Accelerated Intermittent Theta-burst Stimulation (a-iTBS) in Adolescents With Depressive Disorder  
**Conditions:** Depression - Major Depressive Disorder  
**Routing decision:** strong (score 4): 3 study arms; 3 interventions; population spans children and adults

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure - Transcranial magnetic stimulation (TMS) | Procedure - Transcranial magnetic stimulation (TMS) |
| short_title | Accelerated magnetic brain stimulation for depression in adolescents aged 12 to 18 | Magnetic brain stimulation (theta-burst) for teenagers with depression |
| goal | Compare two ways of aiming accelerated magnetic brain stimulation to see whether either one may help teenagers with depression. | Evaluate whether a short, repeated form of magnetic brain stimulation is safe and can help improve depression in teenagers. |
| description | Researchers are testing whether accelerated intermittent theta-burst stimulation, a form of magnetic pulses delivered to the scalp over a short period, can be given safely and comfortably to teenagers with depression. Researchers hope this early study will help shape the design of larger future trials. | Teenagers with depression may need more treatment options. Researchers hope that stimulating a carefully chosen area of the brain with magnetic pulses, found using brain scans, could help ease depression symptoms in this age group. |
| Haiku automatic flags (* = would escalate) | promise_language (will help) | |
| Haiku AI check | objective_misrepresented: Goal: "Compare two ways of aiming accelerated magnetic brain stimulation to see whether ei |  |
| Sonnet automatic flags | | feasibility_trial_described_as_effectiveness |
| Sonnet AI check |  | phase_confusion: Goal: "Evaluate whether a short, repeated form of magnetic brain stimulation is safe and c |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07113548

**You flagged:** Should say it tests this particular online program (personalized vs standard), not online therapy in general.  
**Registry title:** PERSONAE - a Personalized Online Treatment of Depression  
**Conditions:** Depression - Major Depressive Disorder  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy - Talk therapy | Therapy - Talk therapy |
| short_title | Personalized online therapy program for adults with mild to moderate depression | Personalized online talk therapy program for adults with mild to moderate depression |
| goal | Determine whether a personalized online cognitive behavioral therapy program can reduce depression more than a standard one-size-fits-all online program. | Determine whether a personalized online therapy program works better than a standard online program for adults with depression. |
| description | Many people with depression struggle to get regular in-person therapy, and standard online programs follow the same steps for everyone. Researchers hope that tailoring online treatment to each person's specific symptoms could help reduce depression more effectively. | Standard online therapy for depression follows the same steps for everyone, even though people's symptoms differ. Researchers hope a program tailored to each person's symptoms could reduce depression more effectively.</br> |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | misleading_category: "category_label": "Therapy - Talk therapy", unsupported_claim: "Many people with depression struggle to get regular in-person therapy" |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | misleading_category: "category_label": "Therapy - Talk therapy" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07515638

**You flagged:** Haiku had jargon; Sonnet better.  
**Registry title:** Immun4Cure Cohort of Autoimmune Diseases  
**Conditions:** Rheumatoid Arthritis, Systemic Lupus Erythematosus, Systemic Sclerosis, Healthy Adult Volunteers  
**Routing decision:** strong (score 8): conflicting source information: registered observational but lists a drug/device/procedure intervention; 4 study arms; 4 interventions; 4 conditions; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Studying blood, urine and tissue samples in people with autoimmune diseases | Following adults with rheumatoid arthritis, lupus or systemic sclerosis, and healthy volunteers, to study blood markers |
| goal | Identify biological markers that could help distinguish autoimmune diseases such as lupus, arthritis and systemic sclerosis. | Identify biological markers in blood and other samples that can tell apart rheumatoid arthritis, lupus and systemic sclerosis, using adults with and without these diseases. |
| description | Researchers want to learn more about autoimmune diseases such as lupus, arthritis and systemic sclerosis, using samples and health information from people with these conditions and from healthy adults. Participants provide blood samples, answer questionnaires about their health, lifestyle and environment, and may have eye, skin or joint examinations, with optional stool, urine and saliva samples also collected. | These autoimmune diseases affect the body in different ways, and the record describes a need for better biological information about them. Researchers will collect blood and other samples, questionnaires and some eye and skin or joint tests from patients and healthy volunteers, to learn which biological signs set each disease apart. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: the record describes a need for better biological information about them |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06951919

**You flagged:** Is the question home-based programs in general, or this particular program?  
**Registry title:** HOBSCOTCH-MS-Efficacy Trial  
**Conditions:** Multiple Sclerosis, Cognitive Dysfunction, Memory Disorders, Memory Impairment  
**Routing decision:** cheap (score 3): default cheap tier (score 3 < 4); 4 study arms; 5 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Therapy |
| short_title | Home-based problem-solving program for memory and thinking problems in people with multiple sclerosis | At-home coaching program for memory and thinking problems in people with multiple sclerosis |
| goal | Investigate whether a home-based self-management program can improve quality of life and thinking skills in people with multiple sclerosis who have memory problems. | Investigate whether a home-based self-management program can improve quality of life and thinking skills in people with multiple sclerosis and memory problems. |
| description | Memory and thinking problems are common in multiple sclerosis and can affect daily life, while getting regular in-person care can be difficult for many people. Researchers hope this program, delivered through virtual sessions at home, could help people manage these symptoms and improve their quality of life, and could also ease the burden on their caregivers. | People with multiple sclerosis can have memory and thinking problems that affect daily life, and getting care for them can be hard. Researchers hope a program taught one-on-one by video at home could help people manage these problems and ease the burden on their caregivers. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | unsupported_claim: Memory and thinking problems are common in multiple sclerosis and can affect daily life |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06699407

**You flagged:** Chinese herbal pills: Supplement, not Medicine.  
**Registry title:** Qishenyiqi for Ventricular Remodeling After Myocardial Infarction  
**Conditions:** Chronic Stable Heart Failure  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Supplement - Herbal medicine | Supplement - Herbal medicine |
| short_title | Qishenyiqi traditional Chinese herbal pills for heart remodeling after heart attack | Qishenyiqi herbal dripping pills for heart failure after a heart attack |
| goal | Investigate whether taking Qishenyiqi, a traditional Chinese herbal medicine, can improve heart remodeling in people with heart failure after a heart attack. | Determine whether Qishenyiqi herbal pills can improve heart structure and function in people with long-term heart failure after a heart attack. |
| description | After a heart attack, the heart's main pumping chamber can change shape and size over time, a process called ventricular remodeling, which can contribute to chronic heart failure. Researchers hope that this herbal pill could help limit these changes in the heart and support its pumping function. | Qishenyiqi is a traditional Chinese herbal medicine made into small dripping pills. Its effects on changes in the heart's shape and size after a heart attack, known as ventricular remodeling, have not been reported in people with stable long-term heart failure. Researchers hope it could help protect heart structure and function in these patients. |
| Haiku automatic flags (* = would escalate) | supplement_category_without_supplement_type | |
| Haiku AI check | misleading_category: "category_label": "Supplement - Herbal medicine" |  |
| Sonnet automatic flags | | supplement_category_without_supplement_type |
| Sonnet AI check |  | misleading_category: "category_label": "Supplement - Herbal medicine", unsupported_claim: "Qishenyiqi is a traditional Chinese herbal medicine made into small dripping pills." |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06428188

**You flagged:** Category should be Cell therapy (treatment given, not mechanism); Sonnet misdescribed how it works.  
**Registry title:** Sequential CAR-T Cells Targeting BCMA/CD19 in Patients With Relapsed/ Refractory Autoimmune Diseases  
**Conditions:** Autoimmune Diseases, Systemic Lupus Erythematosus, Systemic Lupus Erythematosus Acute, Sjogren's Syndrome  
**Routing decision:** strong (score 6): complex mechanism: car t, car-t, cell therap; complex design: sequential; early or combined phase (safety vs effectiveness framing); 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Cell therapy | Medicine - Cell therapy |
| short_title | Engineered immune cells for lupus or Sjogren's that stopped responding to treatment | Engineered immune cells for lupus, Sjogren's and other autoimmune diseases that returned or resisted treatment |
| goal | Evaluate whether engineered immune cells are safe and effective for hard-to-treat lupus or Sjogren's syndrome. | Evaluate whether engineered immune cells given in sequence are safe and can help people with autoimmune diseases such as lupus or Sjogren's. |
| description | Some people with lupus or Sjogren's syndrome have a disease that has returned or stopped responding to treatment. This trial explores whether immune cells engineered to target two markers, BCMA and CD19, might help. Researchers hope this approach could help control these autoimmune diseases. | People with autoimmune diseases, where the immune system attacks the body's own tissues, can have disease that returns or does not respond to treatment. Researchers hope that immune cells engineered to target the cells driving the disease could eventually offer a new option for these patients. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | objective_misrepresented: Goal: "Evaluate whether engineered immune cells given in sequence are safe and can help pe |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07301255

**You flagged:** Haiku goal had slightly more detail; Sonnet short title more accessible.  
**Registry title:** ENV-294 for Moderate-to-Severe Asthma: A 12-Week Study in Adults  
**Conditions:** Asthma  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Investigational once-daily pill for adults with moderate-to-severe asthma | A once-daily tablet for adults with moderate-to-severe asthma |
| goal | Evaluate whether an investigational daily pill is safe for adults with moderate-to-severe asthma who also use inhaled medicines. | Evaluate whether a new once-daily tablet is safe and can improve asthma control in adults with moderate-to-severe asthma. |
| description | Adults with moderate-to-severe asthma are already using inhaled corticosteroids and long-acting beta-agonist inhalers (medicines that relax the airways) as background treatment. Researchers hope this new daily pill could eventually offer another option, and this study first checks its safety and how the body processes it. | Some adults with moderate-to-severe asthma still have symptoms while using their usual inhaled treatments. Researchers hope this tablet, taken on top of those treatments, could help improve asthma control and lung function. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | objective_misrepresented: Evaluate whether a new once-daily tablet is safe and can improve asthma control in adults , unsupported_claim: Some adults with moderate-to-severe asthma still have symptoms while using their usual inh |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT05624931

**You flagged:** Haiku did not define 'prep'.  
**Registry title:** Reducing Psychological Barriers to PrEP Persistence Among Pregnant and Postpartum Women in Cape Town, South Africa  
**Conditions:** Depression, Posttraumatic Stress Disorder, Pregnancy Related, Medication Adherence  
**Routing decision:** cheap (score 2): default cheap tier (score 2 < 4); population spans children and adults; 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy - Talk therapy | Therapy - Talk therapy |
| short_title | Talk therapy to help pregnant women keep taking HIV prevention pills | Brief talk therapy to help pregnant and postpartum women in Cape Town keep taking HIV prevention medicine |
| goal | Evaluate whether brief talk therapy can help pregnant and postpartum women keep taking HIV prevention medicine (PrEP). | Evaluate whether a short talk therapy program can help pregnant and postpartum women in South Africa keep taking HIV prevention medicine. |
| description | Pregnant women in South Africa face a high risk of HIV, and PrEP, a daily medicine that prevents HIV, is safe and effective during pregnancy. Posttraumatic stress and depression can make it harder for women to keep taking PrEP, and researchers hope that easing these problems could help women stay on it during pregnancy and after birth. | Stress after trauma and depression can make it harder for women to keep taking HIV prevention medicine during pregnancy and after birth, when HIV risk is higher. Researchers hope a brief program built into routine pregnancy care could help women keep taking their medicine.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | objective_misrepresented: Evaluate whether brief talk therapy can help pregnant and postpartum women keep taking HIV, phase_confusion: Evaluate whether brief talk therapy can help pregnant and postpartum women keep taking HIV, unsupported_claim: PrEP, a daily medicine that prevents HIV |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | objective_misrepresented: Evaluate whether a short talk therapy program can help pregnant and postpartum women in So |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07083531

**You flagged:** Sonnet's 'earlier checks or care' looked made up (it was not in the record).  
**Registry title:** Bone Loss, Physical Function and Frailty in Older Women With Sickle Cell Trait Sickle Cell Trait  
**Conditions:** Sickle Cell Disease, Sickle Cell Trait  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Bone thinning, muscle function and frailty in older women with sickle cell trait | Bone thinning, muscle function and frailty in older women with sickle cell trait |
| goal | Determine whether sickle cell trait is a risk factor for bone thinning in older women. | Determine whether sickle cell trait raises the risk of bone thinning, weaker muscle function and frailty in older women. |
| description | Bone thinning, reduced muscle function and frailty are the focus of this study in older women, but it is unclear whether sickle cell trait affects them. Researchers want to learn whether women with and without this hemoglobin blood trait differ in bone density, muscle mass and walking ability. | Researchers want to learn whether carrying sickle cell trait, a inherited change in the blood's hemoglobin, affects bone and muscle health after menopause. Women with and without the trait will have blood tests, bone and muscle scans, questionnaires and simple walking and physical function tests so the two groups can be compared. |
| Haiku automatic flags (* = would escalate) | effect_without_hope_framing | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | objective_misrepresented: Determine whether sickle cell trait raises the risk of bone thinning, weaker muscle functi |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06213402

**You flagged:** Observational: no 'researchers hope'; say what is measured.  
**Registry title:** RADeep Multicenter European Epidemiological Platform for Patients Diagnosed With Rare Anemia Disorders (RADs)  
**Conditions:** Sickle Cell Disease, Thalassemia, Hemolytic; Anemia, Hereditary, Due to Enzyme Disorder, Anemia Due to Membrane Defect  
**Routing decision:** strong (score 6): 4 study arms; complex design: platform; population spans children and adults; 9 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Studying rare anemia disorders across Europe using patient health records | European data platform on rare inherited anemias, including sickle cell disease and thalassemia |
| goal | Understand how common rare anemia disorders are across Europe by collecting clinical and laboratory data from patients' electronic health records. | Understand how common rare anemia disorders are across Europe by collecting health record data from patients. |
| description | Rare anemia disorders are chronic, potentially life-threatening conditions that often present diagnostic challenges, yet data on their prevalence, survival and treatments are fragmented or unavailable across most European countries. Researchers hope that building a standardized European data platform could give clearer information about these rare conditions to support better care. | Data on how many people have rare anemias, how they are treated and how they fare is scattered or missing in most European countries. Researchers will review patients' health records, including clinical and lab information, to build a shared picture of these conditions and how many people are affected. |
| Haiku automatic flags (* = would escalate) | claims_condition_is_common* (common), observational_description_hopes* | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | claims_condition_is_common* (common), effect_without_hope_framing |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07087678

**You flagged:** Check what is measured, the true goal and the hope (is surgery part of it?).  
**Registry title:** Occipital Nerve Stimulation in Chronic Migraine  
**Conditions:** Chronic Migraine, Headache, Refractory Migraine  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Surgery | Surgery |
| short_title | Comparing two types of implanted nerve stimulation for people with chronic migraine | Two types of implanted nerve stimulation at the back of the head for hard-to-treat chronic migraine |
| goal | Compare whether burst-pattern implanted nerve stimulation reduces severe headache days better than standard stimulation in chronic migraine. | Compare two types of electrical stimulation of nerves at the back of the head to see which better reduces headache days in chronic migraine. |
| description | People with chronic migraine that has not responded to treatment often have frequent headaches, and a nerve stimulator implanted at the back of the head that sends steady electrical pulses is already in use for them. Researchers hope a burst-pattern version could reduce moderate to severe headache days more than the current version, and they are also studying its safety. | People with chronic migraine that has not responded to other treatments can have frequent, disabling headaches. Researchers hope a newer, lower-dose stimulation pattern from an implanted device could reduce moderate to severe headache days compared with the stimulation currently used. |
| Haiku automatic flags (* = would escalate) | claims_condition_is_common* (frequent), feasibility_trial_described_as_effectiveness | |
| Haiku AI check | phase_confusion: Compare whether burst-pattern implanted nerve stimulation reduces severe headache days bet, objective_misrepresented: reduces severe headache days better than standard stimulation |  |
| Sonnet automatic flags | | claims_condition_is_common* (frequent), feasibility_trial_described_as_effectiveness |
| Sonnet AI check |  | phase_confusion: Compare two types of electrical stimulation of nerves at the back of the head to see which, exaggerated_innovation: Researchers hope a newer, lower-dose stimulation pattern from an implanted device could re |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06937385

**You flagged:** Muscle injection of numbing medicine: Medicine, not Procedure - Nerve block.  
**Registry title:** 0.5% Bupivacaine Lower Cervical Intramuscular Injection vs IV Medications for Headache Treatment  
**Conditions:** Headache, Migraine, Tension Headache, Occipital Neuralgia  
**Routing decision:** cheap (score 1): default cheap tier (score 1 < 4); 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Bupivacaine injection in the neck versus IV medicines for emergency headache treatment | Numbing medicine injected into neck muscles for headache treatment in the emergency department |
| goal | Determine whether a numbing medicine injected into neck muscles can relieve non-traumatic headache pain as well as standard IV medicines in emergency patients. | Determine whether a numbing medicine injected into neck muscles relieves headache pain as well as the usual IV medicines in adults in the emergency department. |
| description | Emergency department headache treatments often rely on IV medicines that can cause side effects such as confusion and dependency, and some patients still do not get enough pain relief. Researchers hope a neck injection of a numbing medicine could offer a faster, effective option with fewer side effects. | Adults who come to the emergency department with headache often get several IV medicines, which can cause side effects, and some still have pain afterward. Researchers hope a numbing injection in the lower neck muscles could offer pain relief with a different approach.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07316296

**You flagged:** Sonnet explained 'gait' (jargon in the title); keep that.  
**Registry title:** Pharmacologically Modulating the Noradrenergic Arousal System to Reduce Freezing of Gait in Parkinson's Disease: a Multi-centre and Multi-modal Approach  
**Conditions:** Parkinson's Disease (PD), Freezing of Gait, Freezing of Gait Symptoms in Parkinson Disease  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Atomoxetine to reduce freezing of gait in people with Parkinson's disease | Atomoxetine medicine to reduce freezing of gait in people with Parkinson's disease |
| goal | Determine whether a single dose of atomoxetine, a medicine that affects noradrenaline in the brain, can reduce freezing of gait in people with Parkinson's disease. | Determine whether the medicine atomoxetine can reduce freezing of gait, the sudden feeling of feet being stuck, in people with Parkinson's disease. |
| description | Freezing of gait is a sudden, temporary inability to start or continue walking that can make movement unsafe for people with Parkinson's disease. Researchers hope that targeting the brain's noradrenaline system with atomoxetine may reduce these episodes and help people walk more freely. | Freezing of gait is when a person with Parkinson's disease suddenly cannot move their feet while walking. Researchers hope that atomoxetine, a medicine that acts on the brain's noradrenaline system (a chemical messenger involved in alertness), could reduce freezing and help them understand its role. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

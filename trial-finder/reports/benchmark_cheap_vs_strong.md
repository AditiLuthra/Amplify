# Benchmark: cheap tier (Haiku) vs strong tier (Sonnet)

40 unseen recruiting / not-yet-recruiting non-cancer trials across 36 condition searches (seed in data/benchmark/pool.json). Same prompt and schema for both models. No routing or escalation here: both tiers write every card, then the checks run on both.

**How to review:** for each trial read the two cards, then fill in the verdict line. You do not need to read the flags first; they are there to compare against your own judgment.

## Summary (automatic)

| Measure | Count |
|---|---|
| same category label | 33 / 40 |
| same top-level category | 38 / 40 |
| cheap: hard flags | 3 / 40 |
| cheap: AI-check issues | 12 / 40 |
| strong: hard flags | 0 / 40 |
| strong: AI-check issues | 22 / 40 |
| Haiku card passes all checks | 27 / 40 |
| routed cheap | 30 / 40 |
| routed cheap and Haiku passes | 19 / 40 |
| routed strong | 10 / 40 |
| routed strong and Haiku passes | 8 / 40 |

Cost for this run (list prices, no batch discount; cache-write price assumed): Haiku cards $0.019, Sonnet cards $0.166, AI checks $0.033. Per card: Haiku $0.0005, Sonnet $0.0042. Part of each total is the one-off cost of writing the shared prompt to the cache.

## NCT06341517

**Registry title:** Brain Circuitry Therapeutics for Schizophrenia  
**Conditions:** Schizophrenia; Psychosis  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Procedure |
| short_title | Non-invasive cerebellar stimulation to reduce apathy in people with schizophrenia | Magnetic stimulation of the cerebellum for apathy in people with schizophrenia |
| goal | Investigate whether non-invasive stimulation of the cerebellum can improve apathy in people with schizophrenia. | Investigate whether non-invasive magnetic stimulation of the cerebellum can reduce apathy in people with schizophrenia. |
| description | Apathy is one of the negative symptoms of schizophrenia, and this trial focuses on it as a target for treatment. Researchers hope that non-invasive stimulation of the cerebellum, delivered as intermittent theta burst stimulation, could reduce apathy and help patients engage more with daily life. | Apathy and other negative symptoms of schizophrenia, such as loss of motivation, are hard to treat with current options and can limit daily life. Researchers hope that stimulating the cerebellum, a part of the brain at the back of the head, without surgery could help improve these symptoms. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | unsupported_patient_benefit: Researchers hope that non-invasive stimulation of the cerebellum, delivered as intermitten, too_technical: delivered as intermittent theta burst stimulation |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: Apathy and other negative symptoms of schizophrenia, such as loss of motivation, are hard  |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07795554

**Registry title:** The Safety and Effectiveness of dTMS for Reducing Antipsychotic-induced Weight Gain  
**Conditions:** Schizophrenia Spectrum, Schizophrenia, Antipsychotic Induced Weight Gain  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure - Transcranial magnetic stimulation (TMS) | Procedure - Transcranial magnetic stimulation (TMS) |
| short_title | Accelerated magnetic brain stimulation to reduce antipsychotic-induced weight gain in people with schizophrenia | Magnetic brain stimulation to reduce weight gain caused by antipsychotic medicine in people with schizophrenia |
| goal | Determine whether accelerated magnetic brain stimulation can safely reduce weight gain caused by antipsychotic medicines in people with schizophrenia. | Determine whether magnetic brain stimulation can reduce weight gain caused by antipsychotic medicine in people with schizophrenia. |
| description | Antipsychotic medicines often cause weight gain, and there are no proven treatments to reduce it. Researchers hope that repeated magnetic brain stimulation, which may ease cravings, could offer a new way to limit this weight gain. | Weight gain is a common side effect of antipsychotic medicines, and there are no proven treatments for it today. Researchers hope that stimulating the brain with magnetic pulses could help reduce weight gain and shed light on why some people respond better than others. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | exaggerated_innovation: could offer a new way to limit this weight gain |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06780046

**Registry title:** Study That Will Evaluate the Brazilian Population With COPD.  
**Conditions:** COPD (Chronic Obstructive Pulmonary Disease)  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Tracking hospitalizations, flare-ups and deaths in Brazilian adults with severe COPD | Following Brazilian adults with severe COPD to track hospital stays, flare-ups and deaths |
| goal | Understand how severe and very severe COPD progresses in Brazilian patients by following them over time and recording hospitalizations, exacerbations and deaths. | Understand how often adults in Brazil with severe and very severe COPD are hospitalized, have flare-ups or die over time. |
| description | Severe COPD is linked to frequent flare-ups, hospital stays and complications, yet Brazil has little national data on this group of patients. Researchers hope this study will provide local information that could help guide care for Brazilian patients with severe COPD. | There is no national data on people in Brazil with severe or very severe COPD, even though flare-ups drive disease progression, complications and death. Researchers hope this information could improve understanding of how the disease affects this group. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07114120

**Registry title:** Clinical Study on the Treatment of Stable Bronchiectasis With Bailing Capsules Combined With Guben Kechuan Granules  
**Conditions:** Bronchiectasis, COPD  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Chinese herbal capsules and granules added to standard care for stable bronchiectasis | Two traditional Chinese medicines taken together for stable bronchiectasis in adults |
| goal | Investigate whether two Chinese herbal medicines added to standard treatment can reduce flare-ups in adults with stable bronchiectasis. | Determine whether taking Bailing Capsules with Guben Kechuan Granules can reduce flare-ups in adults with stable bronchiectasis. |
| description | Acute exacerbations, or sudden flare-ups, are a key concern for people with stable bronchiectasis. Researchers hope that adding these traditional Chinese medicines to standard Western treatment could reduce how often flare-ups occur. | People with bronchiectasis often have repeated flare-ups of cough and lung symptoms even with standard treatment. Researchers hope this combination of traditional Chinese medicines, added to usual care, could mean fewer flare-ups. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07821697

**Registry title:** Translational Recording and Characterization of Epilepsy Signals Using Subgaleal EEG During Standard-of-care SEEG Monitoring  
**Conditions:** Epilepsy (Treatment Refractory)  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Diagnostic research | Diagnostic research |
| short_title | Testing a under-scalp EEG recording to detect seizures in adults with drug-resistant epilepsy | Testing a scalp-based EEG recording to detect seizures in adults with drug-resistant epilepsy |
| goal | Evaluate whether under-scalp EEG can detect seizures compared with deep brain electrodes in drug-resistant epilepsy. | Determine whether a recording device placed under the scalp can detect seizures as well as standard brain electrodes in adults with drug-resistant epilepsy. |
| description | Monitoring drug-resistant epilepsy often relies on deep brain electrodes implanted to record seizures. Researchers hope a recording placed under the scalp could offer an alternative way to detect and characterize seizures. | Detecting seizures in people with drug-resistant epilepsy currently often requires electrodes placed deep inside the brain during hospital monitoring. Researchers hope a less invasive recording under the scalp could eventually help track seizures more easily. |
| Haiku automatic flags (* = would escalate) | jargon_in_description (characterize) | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07451093

**Registry title:** Epileptiform Potential of Fully Immersive Virtual Reality  
**Conditions:** Epilepsy, Seizure  
**Routing decision:** cheap (score 3): default cheap tier (score 3 < 4); 3 interventions; population spans children and adults

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Diagnostic research |
| short_title | Testing whether virtual reality headsets trigger seizure-related brain activity in people with epilepsy | Checking whether virtual reality headsets trigger abnormal brain activity in people with epilepsy |
| goal | Determine whether using virtual reality headsets, especially with hand controllers, raises seizure risk in people with epilepsy. | Determine whether using a virtual reality headset, with or without hand controls, raises the risk of seizure-like brain activity in people with epilepsy. |
| description | It is not yet known whether wearing immersive virtual reality headsets, with or without hand controllers, could increase seizure risk for people with epilepsy. Researchers hope these findings could help people with epilepsy make safer, more informed choices about using virtual reality. | Virtual reality is increasingly used in games, education and health care, but it is unclear whether it is safe for people with epilepsy. Researchers hope this could show whether virtual reality can be used safely by people with epilepsy or needs precautions. |
| Haiku automatic flags (* = would escalate) | interventional_called_observational* | |
| Haiku AI check | misleading_category: "category_label": "Observational study" |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | misleading_category: "category_label": "Diagnostic research" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06647069

**Registry title:** A Study to Evaluate the Safety and Activity of SAR448501/DR-0201 in Patients With Autoimmune Rheumatic Diseases  
**Conditions:** Systemic Lupus Erythematosus (SLE), Rheumatoid Arthritis (RA)  
**Routing decision:** strong (score 5): complex mechanism: bispecific; complex design: basket; early or combined phase (safety vs effectiveness framing)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine - Immunotherapy |
| short_title | Bispecific antibody SAR448501 for lupus and rheumatoid arthritis | New antibody medicine for adults with lupus or rheumatoid arthritis |
| goal | Determine whether the bispecific antibody SAR448501 is safe and shows early activity in adults with lupus or rheumatoid arthritis. | Evaluate whether a new antibody medicine is safe and can help adults with lupus or rheumatoid arthritis. |
| description | Lupus and rheumatoid arthritis can cause long-term immune-driven damage, and some patients do not respond well to current treatments. Researchers hope this antibody could offer a new option by targeting the immune system. | Lupus and rheumatoid arthritis are autoimmune diseases in which the immune system attacks the body, and current treatments do not work well for everyone. Researchers hope this new antibody medicine could offer another way to calm the overactive immune response. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | phase_confusion: Evaluate whether a new antibody medicine is safe and can help adults with lupus or rheumat, unsupported_claim: current treatments do not work well for everyone |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06350110

**Registry title:** Fourth-gen CAR T Cells Targeting BCMA/CD19 for Refractory Systemic Lupus Erythematosus (SLE)  
**Conditions:** Systemic Lupus Erythematosus, Lupus Nephritis, Autoimmune Diseases, Anti-Neutrophil Cytoplasmic Antibody-Associated Vasculitis  
**Routing decision:** strong (score 4): complex mechanism: car t, car-t, cell therap; early or combined phase (safety vs effectiveness framing); 9 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Cell therapy | Medicine - Cell therapy |
| short_title | Engineered immune cell infusion for lupus that has not responded to standard treatment | CAR T-cell therapy for lupus and related autoimmune diseases that have not responded to treatment |
| goal | Evaluate whether engineered immune cells are safe at higher doses for adults with treatment-resistant lupus. | Evaluate whether engineered immune cells that target two types of immune cells are safe for people with hard-to-treat lupus. |
| description | Some people with lupus do not respond to standard treatments or relapse after them, leaving few options to control the disease. Researchers hope that engineered immune cells could help control lupus in these patients. | People with lupus that does not respond to current treatments can keep having flares and organ damage. Researchers hope that resetting the overactive immune system with engineered T cells could eventually offer a new option for these patients. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT04897334

**Registry title:** Transcranial Direct Current Stimulation and Rehabilitation to Ameliorate Impairments in Neurocognition After Stroke  
**Conditions:** Ischemic Stroke, Cognitive Impairment  
**Routing decision:** strong (score 4): 3 interventions; ambiguous patient experience: behavioral + operative; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Procedure - Transcranial direct current stimulation (tDCS) |
| short_title | Brain stimulation with cognitive training to improve thinking after stroke | Gentle brain stimulation with memory exercises to improve thinking after stroke |
| goal | Determine whether transcranial direct current stimulation (tDCS), a mild electrical brain stimulation, combined with cognitive training can improve thinking skills in people with stroke. | Determine whether gentle electrical brain stimulation combined with memory exercises can improve thinking skills in people recovering from a stroke. |
| description | Many stroke survivors experience lasting problems with memory, attention and thinking, which can affect daily life. Researchers hope that adding gentle brain stimulation to cognitive training could help improve these thinking skills after stroke. | Many people have lasting problems with memory and thinking after a stroke, which can affect daily life and independence. Researchers hope that painless stimulation through the scalp, paired with mental exercises, could help the brain recover these skills. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: painless stimulation through the scalp |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06849128

**Registry title:** NeuroReAlign Therapy for Cognitive Rehabilitation in Patients with Stroke  
**Conditions:** Stroke  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Therapy |
| short_title | A combined motor, sensory and cognitive training program to improve thinking after stroke | A combined movement, sensory and thinking therapy to improve cognition in stroke survivors |
| goal | Determine whether a movement and thinking training program improves cognition more than cognitive training alone after stroke. | Determine whether a combined movement, sensory and thinking-skills therapy improves cognition in stroke survivors more than standard cognitive training. |
| description | Thinking and memory problems can persist for months after a stroke, affecting daily life for survivors. Researchers hope that combining movement, sensory and thinking exercises could improve cognition more than thinking exercises alone. | Many stroke survivors have lasting problems with memory, attention and thinking that can affect daily life. Researchers hope this combined approach could work better than standard cognitive exercises alone to help recovery of thinking skills. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07028216

**Registry title:** Mindful Self-compassion for Anxiety and Depression: Impact of Delivery Method  
**Conditions:** Anxiety Disorders, Generalized Anxiety Disorder, Social Anxiety Disorder, Panic Disorder  
**Routing decision:** cheap (score 1): default cheap tier (score 1 < 4); 7 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Lifestyle - Meditation | Lifestyle - Meditation |
| short_title | Mindful self-compassion course delivered in person or by video for anxiety and depression | Mindful self-compassion course, in person or by video, for adults with anxiety or depression |
| goal | Compare in-person and videoconference delivery of a mindful self-compassion course for people with anxiety or depression. | Compare whether a mindful self-compassion course works as well by video call as in person for adults with anxiety or depression. |
| description | Anxiety and depression can be persistent and affect daily life, and mindful self-compassion training is one approach studied for these symptoms. Researchers hope that delivering the course by video could offer a option that works as well as in-person sessions. | Anxiety and depression are common and often involve harsh self-criticism, and not everyone can easily attend in-person classes. Researchers hope a self-compassion course taught online could ease symptoms as well as one taught face to face.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: Anxiety and depression are common and often involve harsh self-criticism, eligibility_implication_wrong: for adults with anxiety or depression |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07389473

**Registry title:** Evaluate the Effects of Long-term Use of Psychotropic Medications on Eye Movement Patterns With the Gaize Device  
**Conditions:** ADHD, Depression Disorders, Mood Disorders, Anxiety Disorder Generalized  
**Routing decision:** strong (score 4): conflicting source information: registered observational but lists a drug/device/procedure intervention; 5 conditions; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Diagnostic research | Diagnostic research |
| short_title | Testing whether an eye-movement device can detect long-term psychiatric medication use | Eye movement tracking device to detect long-term psychiatric medication use in adults |
| goal | Determine whether eye movement patterns measured by the Gaize device can identify people taking psychiatric medicines long term. | Evaluate whether an eye-tracking device can detect eye movement patterns linked to long-term psychiatric medication use in adults. |
| description | Knowing whether someone is actually taking a psychiatric medication usually depends on what they report, which may not always be accurate. Researchers hope an objective measure of eye movements could one day help clinicians recognize medication use more reliably. | There is currently no simple, objective way to see how long-term psychiatric medications show up in eye movements. Researchers hope this device could one day offer an easy, objective way to recognize these medication effects. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: There is currently no simple, objective way to see how long-term psychiatric medications s |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07795125

**Registry title:** Rimegepant For Endometriosis Pain  
**Conditions:** Endometriosis, Endometriosis-related Pain  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Rimegepant capsules to relieve pelvic pain in women with endometriosis | A pill taken every other day to reduce pain from endometriosis |
| goal | Investigate whether rimegepant capsules can reduce endometriosis-related pain in women with moderate-to-severe pain. | Investigate whether rimegepant, a pill, can reduce pelvic and period pain in women with endometriosis. |
| description | Pelvic pain and menstrual pain are common, distressing symptoms of endometriosis. Researchers hope rimegepant could help reduce these pains for women living with the condition. | Many women with endometriosis live with moderate to severe pelvic and menstrual pain that is not well controlled by current options. Researchers hope this pill could offer a new way to ease that pain. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: that is not well controlled by current options, exaggerated_innovation: Researchers hope this pill could offer a new way to ease that pain. |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07144904

**Registry title:** Assessing the Efficacy of Indocyanine Green for Ureter Identification During Robot-Assisted Surgery in Advanced-Stage Endometriosis  
**Conditions:** Indocyanine Green (ICG), Robotic Surgical Procedure, Deep Infiltrating Endometriosis (DIE), Endometriosis Pelvic  
**Routing decision:** strong (score 4): 2 interventions of different kinds; ambiguous patient experience: medicinal + operative; 9 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Surgery |
| short_title | Indocyanine green dye to help identify ureters during robot-assisted surgery for endometriosis | Glowing dye to help find the ureter during robotic surgery for advanced endometriosis |
| goal | Investigate whether a fluorescent dye can help surgeons locate the ureters during robot-assisted surgery for advanced endometriosis. | Determine whether a glowing dye can help surgeons find the ureter faster and more safely during robotic surgery for advanced endometriosis. |
| description | Surgery to remove advanced endometriosis can be lengthy and carries a risk of injury to the ureters, the tubes that carry urine from the kidneys. Researchers hope that using indocyanine green fluorescence imaging to identify the ureters could shorten operative time and reduce the risk of ureteral injury. | In advanced endometriosis surgery, scar-like tissue can hide the ureter, the tube that carries urine from the kidney, which makes it hard to find and easy to injure. Researchers hope a fluorescent dye seen through the surgical camera could make the ureter easier to spot and shorten the operation.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: scar-like tissue can hide the ureter |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06832735

**Registry title:** Health-related Quality of Life of Women with Polycystic Ovary Syndrome At Sohag University Hospital  
**Conditions:** Polycystic Ovary Syndrome (PCOS) Women  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Quality of life and influencing factors in women with polycystic ovary syndrome | Quality of life in women with polycystic ovary syndrome (PCOS) in Egypt |
| goal | Understand how polycystic ovary syndrome affects women's health-related quality of life and which factors influence it. | Understand how polycystic ovary syndrome affects women's quality of life and which factors make it better or worse. |
| description | Women with polycystic ovary syndrome often experience anxiety, depression and markedly reduced quality of life, yet there has been no nationally representative study of this in Egypt. Researchers hope this study will help clarify the quality of life of these women and the factors affecting it. | Women with polycystic ovary syndrome are known to often have anxiety, depression and a lower quality of life, but little is known about how this looks for women in Egypt. Researchers hope the findings could help doctors better understand what affects these women's daily wellbeing. |
| Haiku automatic flags (* = would escalate) | promise_language (will help) | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07736079

**Registry title:** Evaluation of Serum Preptin Levels in Patients With Polycystic Ovary Syndrome  
**Conditions:** Polycystic Ovary Syndrome (PCOS), Insulin Resistance  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Measuring preptin levels in women with polycystic ovary syndrome | Measuring preptin, an insulin-related hormone, in women with polycystic ovary syndrome |
| goal | Understand how blood levels of preptin, a pancreatic peptide, relate to insulin resistance in women with polycystic ovary syndrome. | Understand how blood levels of preptin, a hormone linked to insulin, relate to insulin resistance in women with polycystic ovary syndrome. |
| description | Polycystic ovary syndrome is a common hormone disorder in women of reproductive age that is closely linked to insulin resistance and metabolic problems. Researchers hope measuring preptin, a peptide released alongside insulin, could help explain how these problems develop. | Polycystic ovary syndrome is a common hormone disorder that is closely linked to insulin resistance, but little is known about preptin levels in affected women. Researchers hope this could improve understanding of how the condition affects the body's handling of sugar. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07055113

**Registry title:** Adapting Rehabilitation Delivery for Maximum Impact at Home-2 (ReDI-2)  
**Conditions:** Knee Osteoarthritis, Hip Osteoarthritis  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy - Physical therapy | Therapy - Physical therapy |
| short_title | Virtual physical therapy at home for rural adults with hip or knee arthritis | Virtual physical therapy at home for rural adults with hip or knee arthritis |
| goal | Determine whether individual or group-based virtual physical therapy at home can help rural adults with hip or knee arthritis more than usual care. | Compare one-on-one and group virtual physical therapy for rural adults with hip or knee arthritis, to see which helps them manage their condition better. |
| description | Rural residents with hip or knee arthritis often have difficulty getting physical therapy close to home, and arthritis can make daily activities and physical activity hard. Researchers hope that delivering physical therapy by video in patients' own homes could help people become more active in managing their condition. | People with hip or knee arthritis who live in rural areas often struggle to get physical therapy close to home, which can make daily activity harder. Researchers hope video-based therapy delivered at home could make effective care easier to reach. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | objective_misrepresented: Compare one-on-one and group virtual physical therapy for rural adults with hip or knee ar, unsupported_patient_benefit: to see which helps them manage their condition better |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06605963

**Registry title:** PPV-06 Vaccine in Inflammatory Knee Osteoarthritis  
**Conditions:** Osteoarthritis, Knee  
**Routing decision:** cheap (score 2): default cheap tier (score 2 < 4); complex mechanism: immunotherap

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Vaccine | Medicine - Vaccine |
| short_title | Immunization against IL-6 to reduce pain in inflammatory knee osteoarthritis | Vaccine that trains the body to block inflammation, for knee osteoarthritis with inflammation |
| goal | Investigate whether a vaccine that prompts the body to block inflammation-driving IL-6 can reduce pain and improve function in knee osteoarthritis. | Investigate whether a vaccine against an inflammation-causing molecule can reduce pain and improve movement in people with inflammatory knee osteoarthritis. |
| description | Knee osteoarthritis can cause ongoing pain and limit physical function, and the inflammatory protein IL-6 is thought to contribute to the disease. Researchers hope that prompting the body to make antibodies against IL-6 could reduce pain and improve physical functioning. | Knee osteoarthritis can cause ongoing pain and make everyday movement difficult, and inflammation is thought to play a part. Researchers hope that teaching the body to neutralize a key inflammation molecule could ease pain and help people move better. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07780890

**Registry title:** A Study to Assess Brillouin Hydration Mapping for the Evaluation of Ocular Tissues and Diseases  
**Conditions:** Fuchs Endothelial Corneal Dysfunction, Open Angle Glaucoma (OAG), Dry Eye Disease (DED), Keratoconus  
**Routing decision:** cheap (score 1): default cheap tier (score 1 < 4); 5 conditions; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Diagnostic research - Imaging | Diagnostic research - Imaging |
| short_title | Developing a light-based eye imaging tool to measure tissue hydration in several eye conditions | Developing an eye scan that measures water content and stiffness of eye tissue |
| goal | Develop a light-based microscope that measures hydration and biomechanical properties of living eye tissues in people with eye conditions. | Develop a light-based eye scanner that measures tissue stiffness and water content in people with common eye conditions. |
| description | Doctors have limited ways to measure how hydrated and mechanically sound the tissues of the eye are in living people. Researchers hope this new tool could help evaluate eye tissues and diseases such as Fuchs endothelial corneal dysfunction, glaucoma, dry eye disease, keratoconus and LASIK-related changes. | Doctors have few ways to measure the stiffness and water content of eye tissue directly in a living eye, which can matter in conditions like keratoconus, glaucoma and dry eye. Researchers hope this scanner could eventually help doctors better evaluate and monitor eye diseases. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: measures tissue stiffness and water content in people with common eye conditions |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT05786196

**Registry title:** Multicenter Glaucoma Study Investigating Standalone Canaloplasty  
**Conditions:** Primary Open Angle Glaucoma  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Surgery - Procedure | Surgery |
| short_title | Standalone canaloplasty surgery to lower eye pressure in mild to moderate glaucoma | Two eye surgery devices compared for lowering eye pressure in mild to moderate open-angle glaucoma |
| goal | Determine whether one surgical device for canaloplasty works as well as another for lowering eye pressure in glaucoma. | Compare two devices used in canaloplasty eye surgery to see which better lowers eye pressure in people with mild to moderate open-angle glaucoma. |
| description | Glaucoma can damage the optic nerve when eye pressure stays too high, and lowering that pressure is the main goal of treatment. Researchers hope a standalone canaloplasty procedure could lower eye pressure without needing medication or additional surgery. | Glaucoma raises pressure inside the eye and can damage vision, and many people depend on daily eye drops to control it. Researchers hope canaloplasty, which opens the eye's natural drainage channel, could lower eye pressure without the need for medication. |
| Haiku automatic flags (* = would escalate) | subcategory_not_on_list* (Procedure) | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07369713

**Registry title:** Efficacy and Safety of Accelerated Intermittent Theta-burst Stimulation (a-iTBS) in Adolescents With Depressive Disorder  
**Conditions:** Depression - Major Depressive Disorder  
**Routing decision:** strong (score 4): 3 study arms; 3 interventions; population spans children and adults

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure - Transcranial magnetic stimulation (TMS) | Procedure - Transcranial magnetic stimulation (TMS) |
| short_title | Accelerated theta-burst magnetic brain stimulation for adolescents with depression | Accelerated magnetic brain stimulation for teenagers with depression |
| goal | Evaluate whether accelerated theta-burst magnetic brain stimulation is feasible, safe and potentially helpful for teenagers with depression. | Investigate whether accelerated magnetic stimulation of a targeted brain area can safely improve depression symptoms in teenagers. |
| description | Depression in teenagers needs effective treatment options, and researchers are looking for new ways to help them. Researchers hope this magnetic brain stimulation approach could become an option for teens with depression, and first need to check whether it is feasible, safe and acceptable. | Many teenagers with depression do not get enough relief from current treatments. Researchers hope that carefully targeted, short-burst magnetic stimulation could offer a new, non-surgical option for this age group. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | feasibility_trial_described_as_effectiveness |
| Sonnet AI check |  | phase_confusion: Investigate whether accelerated magnetic stimulation of a targeted brain area can safely i, exaggerated_innovation: could offer a new, non-surgical option for this age group, unsupported_claim: Many teenagers with depression do not get enough relief from current treatments. |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07113548

**Registry title:** PERSONAE - a Personalized Online Treatment of Depression  
**Conditions:** Depression - Major Depressive Disorder  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Therapy - Talk therapy |
| short_title | Personalized online cognitive behavioral therapy app for adults with mild to moderate depression | Personalized online talk therapy program for adults with mild to moderate depression |
| goal | Determine whether a personalized online therapy program delivered by app can reduce depression more than standard online treatment. | Determine whether a personalized online therapy program works better than standard online therapy for adults with mild to moderate depression. |
| description | Many people with depression do not find relief from one-size-fits-all treatments, and online therapy options may not address each person's specific symptoms. Researchers hope a program tailored to individual symptoms could make online treatment more effective. | Standard online therapy for depression follows the same steps for everyone, even though depression symptoms differ from person to person. Researchers hope that tailoring the program to each person's main symptoms could ease depression more effectively.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | unsupported_claim: Many people with depression do not find relief from one-size-fits-all treatments, and onli |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | misleading_category: "category_label": "Therapy - Talk therapy" — the record describes a 12-week online iCBT pr |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07515638

**Registry title:** Immun4Cure Cohort of Autoimmune Diseases  
**Conditions:** Rheumatoid Arthritis, Systemic Lupus Erythematosus, Systemic Sclerosis, Healthy Adult Volunteers  
**Routing decision:** strong (score 8): conflicting source information: registered observational but lists a drug/device/procedure intervention; 4 study arms; 4 interventions; 4 conditions; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Biomarker cohort study for rheumatoid arthritis, lupus and systemic sclerosis patients | Studying blood and health data in people with rheumatoid arthritis, lupus or systemic sclerosis |
| goal | Understand how autoimmune diseases develop by studying biological and clinical data from people with rheumatoid arthritis, lupus or systemic sclerosis. | Identify biological markers in blood and other samples that help tell apart rheumatoid arthritis, lupus and systemic sclerosis. |
| description | Researchers want a shared database and biobank of clinical and biological information from people with autoimmune diseases and healthy volunteers. They hope these data could help identify biomarkers that distinguish these diseases and inform future research. | Autoimmune diseases are complex and hard to tell apart or predict, and researchers still lack reliable biological signs to guide care. Researchers hope that building a large collection of health information and samples from patients and healthy volunteers could help improve how these diseases are understood and diagnosed in the future. |
| Haiku automatic flags (* = would escalate) | jargon* (short_title: Biomarker), jargon* (short_title: cohort), jargon_in_description (biomarkers) | |
| Haiku AI check | objective_misrepresented: "goal": "Understand how autoimmune diseases develop by studying biological and clinical da |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06951919

**Registry title:** HOBSCOTCH-MS-Efficacy Trial  
**Conditions:** Multiple Sclerosis, Cognitive Dysfunction, Memory Disorders, Memory Impairment  
**Routing decision:** cheap (score 3): default cheap tier (score 3 < 4); 4 study arms; 5 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy - Talk therapy | Therapy - Talk therapy |
| short_title | Home-based problem-solving therapy for memory and thinking problems in people with multiple sclerosis | At-home coaching program for memory and thinking problems in people with multiple sclerosis |
| goal | Investigate whether a home-based program can improve thinking and quality of life in people with MS and memory problems. | Investigate whether a home-based coaching program can improve quality of life and thinking skills in people with multiple sclerosis. |
| description | Memory and thinking problems are common in multiple sclerosis and can affect daily life, yet access to care can be difficult for many patients. Researchers hope a program delivered at home, based on problem-solving therapy, could help people manage these symptoms and improve their quality of life. | Many people with multiple sclerosis have memory and thinking problems, and getting care for them can be hard. Researchers hope a virtual program teaching problem-solving strategies could help people manage these symptoms and ease the burden on their caregivers. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06699407

**Registry title:** Qishenyiqi for Ventricular Remodeling After Myocardial Infarction  
**Conditions:** Chronic Stable Heart Failure  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Qishenyiqi pills for heart enlargement after heart attack in heart failure patients | Qishenyiqi dripping pills for heart enlargement and weakness after a heart attack |
| goal | Investigate whether Qishenyiqi pills can reduce heart enlargement in people with heart failure after a heart attack. | Investigate whether Qishenyiqi dripping pills, a traditional Chinese medicine, can improve heart structure and function in people with heart failure after a heart attack. |
| description | After a heart attack, the heart can enlarge and weaken over time, which can worsen heart failure. Researchers hope Qishenyiqi pills could offer a new treatment strategy that helps limit this heart enlargement and improve heart function. | After a heart attack, the heart can change shape and grow weaker, leading to long-term heart failure. Researchers hope this medicine could reduce these changes and offer a new way to treat chronic heart failure.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | unsupported_patient_benefit: Researchers hope Qishenyiqi pills could offer a new treatment strategy that helps limit th |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06364644

**Registry title:** Understanding and Addressing Risks of Low Socioeconomic Status and Diabetes for Heart Failure  
**Conditions:** Type2diabetes, Heart Failure, Obesity  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Lifestyle - Exercise | Lifestyle - Exercise |
| short_title | Exercise and problem-solving program for low-income adults with diabetes and obesity | Community health worker and YMCA exercise support to prevent heart failure in people with diabetes and low income |
| goal | Determine whether a community exercise and problem-solving program improves fitness in low-income adults with type 2 diabetes. | Determine whether a community program with problem-solving training, health worker support and exercise coaching improves fitness in people with type 2 diabetes, obesity and low income. |
| description | Low socioeconomic status, type 2 diabetes and obesity can raise the risk of developing heart failure. Researchers hope a program combining problem-solving training, community health worker support and YMCA exercise could improve fitness and help prevent heart failure. | People with type 2 diabetes, obesity and low socioeconomic status face a higher risk of heart failure, and they often have limited access to support for healthy living. Researchers hope that combining coaching, community health workers and exercise support could help improve fitness and lower this risk. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | eligibility_implication_wrong: Short title: "Community health worker and YMCA exercise support to prevent heart failure i |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06428188

**Registry title:** Sequential CAR-T Cells Targeting BCMA/CD19 in Patients With Relapsed/ Refractory Autoimmune Diseases  
**Conditions:** Autoimmune Diseases, Systemic Lupus Erythematosus, Systemic Lupus Erythematosus Acute, Sjogren's Syndrome  
**Routing decision:** strong (score 6): complex mechanism: car t, car-t, cell therap; complex design: sequential; early or combined phase (safety vs effectiveness framing); 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Cell therapy | Medicine - Immunotherapy |
| short_title | Sequential CAR-T cell therapy targeting BCMA and CD19 for relapsed autoimmune diseases | Engineered immune cells (CAR-T) for lupus, Sjogren's and other autoimmune diseases that returned or resisted treatment |
| goal | Investigate whether sequential CAR-T cell immunotherapy, using immune cells engineered to target BCMA or CD19, can treat relapsed or treatment-resistant autoimmune diseases such as lupus or Sjogren's syndrome. | Evaluate whether engineered immune cells that target two proteins on immune cells are safe and effective for people with hard-to-treat autoimmune diseases such as lupus. |
| description | People with autoimmune diseases such as lupus or Sjogren's syndrome may not respond to standard treatments or may relapse after them. Researchers hope that reprogrammed immune cells targeting BCMA and CD19 could reduce disease activity in these patients. | People with autoimmune diseases like lupus or Sjogren's syndrome can continue to have symptoms even after several treatments. Researchers hope that resetting the overactive immune system with a patient's own engineered cells could eventually offer a new way to control these diseases. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | objective_misrepresented: Investigate whether sequential CAR-T cell immunotherapy, using immune cells engineered to  |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: resetting the overactive immune system with a patient's own engineered cells |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07596680

**Registry title:** CD19/BCMA-Targeted Universal CAR-T Cell Injection for the Treatment of Autoimmune Diseases  
**Conditions:** SLE - Systemic Lupus Erythematosus, Systemic Sclerosis, ANCA Associated Vasculitis, Idiopathic Inflammatory Myopathies  
**Routing decision:** strong (score 4): complex mechanism: car t, car-t, cell therap; 15 primary outcomes; 5 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Cell therapy | Medicine - Cell therapy |
| short_title | Modified immune cell infusion for autoimmune diseases such as lupus and systemic sclerosis | Donor-derived CAR-T cell therapy for adults with lupus and other autoimmune diseases |
| goal | Evaluate whether modified immune cell infusions are safe and help adults with autoimmune diseases like lupus. | Evaluate whether a ready-made CAR-T cell therapy is safe and can help adults with autoimmune diseases such as lupus. |
| description | Autoimmune diseases such as lupus, systemic sclerosis and Sjögren's syndrome occur when the immune system attacks the body's own tissues, and active disease can be difficult to bring under control. Researchers hope this cell-based approach, which targets immune cells that produce harmful autoantibodies, could help reduce disease activity. | People with autoimmune diseases like lupus, systemic sclerosis and vasculitis often continue to have active disease despite current treatments, because their immune system keeps making antibodies that attack the body. Researchers hope this immune cell therapy could reset the harmful immune response and ease the disease. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: Donor-derived CAR-T cell therapy for adults with lupus and other autoimmune diseases |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07301255

**Registry title:** ENV-294 for Moderate-to-Severe Asthma: A 12-Week Study in Adults  
**Conditions:** Asthma  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Oral ENV-294 tablets tested for moderate-to-severe asthma in adults | New daily tablet for adults with moderate-to-severe asthma |
| goal | Evaluate whether the oral investigational drug ENV-294 is safe and may help control asthma in adults with moderate-to-severe asthma. | Evaluate whether a new once-daily tablet is safe and can improve asthma control in adults with moderate-to-severe asthma. |
| description | Adults with moderate-to-severe asthma are already treated with inhaled corticosteroids and long-acting beta2-agonists, and some still need better options for controlling their symptoms. Researchers hope ENV-294 could add to asthma control and improve lung function for these patients. | Some adults with moderate-to-severe asthma still have symptoms despite taking their usual inhaled medicines. Researchers hope this tablet could eventually offer an additional way to improve asthma control and lung function. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | unsupported_claim: some still need better options for controlling their symptoms |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | objective_misrepresented: Evaluate whether a new once-daily tablet is safe and can improve asthma control in adults  |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07858123

**Registry title:** Safety and Efficacy Comparison Between CHF5993 100/6 12.5µg pMDI to Seretide Evohaler 125/25µg pMDI in Adolescent Subjects With Asthma  
**Conditions:** Asthma  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | New three-drug asthma inhaler versus standard inhaler for teens with uncontrolled asthma | Three-medicine inhaler compared with a standard inhaler for teenagers with uncontrolled asthma |
| goal | Compare a new three-drug inhaler with a standard inhaler for improving breathing in teens with asthma. | Compare a new three-medicine inhaler with a standard two-medicine inhaler for teenagers whose asthma is not well controlled. |
| description | Many teenagers with asthma still have symptoms even while using inhaled steroids with long-acting medicines, so they need better options for control. Researchers hope a new inhaler combining three medicines could improve lung function and asthma control in this age group. | Some teenagers still have asthma symptoms despite using their current inhalers. Researchers hope the new inhaler could help them breathe better and control their asthma more effectively. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07932145

**Registry title:** Early Mineralocorticoid Receptor Antagonist Therapy for Low-Renin Essential Hypertension  
**Conditions:** Hypertension (HTN), Low-Renin Essential Hypertension  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Early eplerenone treatment to lower blood pressure in adults with low-renin hypertension | Eplerenone as early treatment for high blood pressure with low renin levels |
| goal | Determine whether starting eplerenone early lowers blood pressure more than standard treatment in adults with low-renin essential hypertension. | Compare eplerenone with a standard blood pressure medicine as early treatment for adults with high blood pressure and low renin levels. |
| description | Controlling blood pressure in low-renin essential hypertension can require several medications, adding to the treatment burden for patients. Researchers hope that starting eplerenone early could lower blood pressure more effectively and reduce the number of medications needed. | Standard blood pressure medicines do not always control blood pressure well, and many people end up needing several drugs. Researchers hope that starting with eplerenone, which targets a hormone pathway linked to low-renin hypertension, could lower blood pressure more and reduce the number of medicines needed. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: which targets a hormone pathway linked to low-renin hypertension, unsupported_claim: Standard blood pressure medicines do not always control blood pressure well, and many peop |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT05552547

**Registry title:** Home BP Monitoring  
**Conditions:** High Blood Pressure  
**Routing decision:** cheap (score 2): default cheap tier (score 2 < 4); population spans children and adults; 5 primary outcomes

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Diagnostic research | Diagnostic research |
| short_title | Home blood pressure monitoring to diagnose high blood pressure in African American teens | Home blood pressure checks to diagnose high blood pressure in African American teens |
| goal | Determine whether home blood pressure readings can accurately diagnose high blood pressure in African American teens. | Determine whether blood pressure measured at home can accurately diagnose high blood pressure in African American teenagers. |
| description | Many cases of high blood pressure in teens are missed, and the usual diagnosis requires three or more office measurements on separate days, which is inconvenient and can be inaccurate. Researchers hope that measuring blood pressure at home could offer a more convenient and reliable way to identify teens with high blood pressure, especially in African American teens, who are at higher risk. | High blood pressure in teens is often missed, since diagnosis usually needs several office visits and office readings can be misleading. Researchers hope home measurements could offer a more convenient and reliable way to identify teens who have it. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT05624931

**Registry title:** Reducing Psychological Barriers to PrEP Persistence Among Pregnant and Postpartum Women in Cape Town, South Africa  
**Conditions:** Depression, Posttraumatic Stress Disorder, Pregnancy Related, Medication Adherence  
**Routing decision:** cheap (score 2): default cheap tier (score 2 < 4); population spans children and adults; 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy - Talk therapy | Therapy - Talk therapy |
| short_title | Cognitive behavioral talk therapy to help pregnant women keep taking HIV prevention pills | Short talk therapy to help pregnant and postpartum women in Cape Town keep taking HIV prevention medicine |
| goal | Evaluate whether a brief cognitive behavioral intervention for depression and trauma-related stress is feasible and acceptable for pregnant and postpartum women taking PrEP. | Evaluate whether a short talk therapy program can help pregnant and postpartum women with depression or trauma stress keep taking HIV prevention medicine. |
| description | Pregnant women in South Africa face high HIV risk, and depression and trauma-related stress can make it harder to keep taking PrEP, which is safe and effective during pregnancy. Researchers hope that addressing these psychological barriers could help women stay on PrEP during pregnancy and after birth. | Depression and trauma-related stress can make it harder for women in South Africa to keep taking HIV prevention medicine during pregnancy and breastfeeding, when HIV risk is higher. Researchers hope that building coping and problem-solving skills could help women stay on their medicine and protect their health.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | objective_misrepresented: Evaluate whether a short talk therapy program can help pregnant and postpartum women with  |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07603063

**Registry title:** A Descriptive Study of the Correlation Between Postpartum Depression and Body Image Dissatisfaction, Self-objectification, and Social Media Appearance Comparison  
**Conditions:** Postpartum Depression  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Linking postpartum depression to body image and social media appearance comparison | How body image and social media comparison relate to postpartum depression in new mothers |
| goal | Understand how postpartum depression relates to body image dissatisfaction, self-objectification, and comparing appearance on social media in new mothers. | Understand how body image dissatisfaction, self-objectification and comparing appearance on social media are linked to postpartum depression in women after childbirth. |
| description | Many new mothers experience depression after childbirth, and changes to their bodies may add to emotional strain. Researchers hope to better understand how body image concerns and social media comparisons relate to postpartum depression, which could help guide future support. | Many women experience depression after giving birth, and little is known about how feelings about their bodies and social media use may play a part. Researchers hope these findings could help identify women at higher risk and guide future support. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07083531

**Registry title:** Bone Loss, Physical Function and Frailty in Older Women With Sickle Cell Trait Sickle Cell Trait  
**Conditions:** Sickle Cell Disease, Sickle Cell Trait  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Whether sickle cell trait affects bone thinning and frailty in older women | Bone thinning, muscle function and frailty in older women with sickle cell trait |
| goal | Determine whether sickle cell trait is a risk factor for bone thinning, and whether it reduces muscle function and increases frailty, in older women of African descent. | Determine whether sickle cell trait raises the risk of bone thinning, weaker muscles and frailty in older women. |
| description | Bone thinning and frailty become more common with age, and some people may be more affected than others, but the reasons are not well understood. Researchers hope this study can clarify whether sickle cell trait contributes to weaker bones, muscle loss and frailty in older women. | Little is known about how carrying sickle cell trait affects bone and muscle health as women age. Researchers hope this study could show whether women with the trait need earlier checks or care for bone loss and frailty.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_patient_benefit: Researchers hope this study could show whether women with the trait need earlier checks or |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06213402

**Registry title:** RADeep Multicenter European Epidemiological Platform for Patients Diagnosed With Rare Anemia Disorders (RADs)  
**Conditions:** Sickle Cell Disease, Thalassemia, Hemolytic; Anemia, Hereditary, Due to Enzyme Disorder, Anemia Due to Membrane Defect  
**Routing decision:** strong (score 6): 4 study arms; complex design: platform; population spans children and adults; 9 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Collecting patient records to track rare anemia disorders across Europe | European health record platform for people with rare inherited anemias |
| goal | Determine how common rare anemia disorders are in Europe by reviewing existing patient health records. | Understand how common rare anemia disorders are across Europe by collecting health record data from patients. |
| description | Rare anemia disorders are chronic conditions that are hard to diagnose and manage, and data on how many people they affect is fragmented across European countries. Researchers hope a shared European platform could give a clearer picture of how these disorders occur and are treated. | Data on how many people have rare anemias, how they are affected and how they are treated is scattered or missing in many European countries, which makes diagnosis and care harder to improve. Researchers hope a shared platform can give a clearer picture of these conditions and support better care in the future. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | none |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07087678

**Registry title:** Occipital Nerve Stimulation in Chronic Migraine  
**Conditions:** Chronic Migraine, Headache, Refractory Migraine  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Surgery | Surgery |
| short_title | Nerve stimulator implanted during surgery to compare two patterns for chronic migraine | Implanted nerve stimulator at the back of the head for hard-to-treat chronic migraine |
| goal | Determine whether burst-pattern nerve stimulation reduces bad headache days more than standard stimulation in chronic migraine. | Compare two types of electrical stimulation of the nerves at the back of the head for people with chronic migraine that has not responded to treatment. |
| description | Many people with chronic migraine do not get enough relief from standard treatments, and existing implanted nerve stimulation does not help everyone. Researchers hope a newer burst pattern of stimulation could reduce moderate to severe headache days more effectively than the standard approach. | Many people with chronic migraine continue to have frequent, disabling headaches even after trying other treatments. Researchers hope a newer pattern of nerve stimulation from an implanted device could reduce moderate to severe headache days compared with the stimulation currently used. |
| Haiku automatic flags (* = would escalate) | feasibility_trial_described_as_effectiveness | |
| Haiku AI check | phase_confusion: Determine whether burst-pattern nerve stimulation reduces bad headache days more than stan, exaggerated_innovation: Researchers hope a newer burst pattern of stimulation could reduce moderate to severe head |  |
| Sonnet automatic flags | | feasibility_trial_described_as_effectiveness |
| Sonnet AI check |  | exaggerated_innovation: Researchers hope a newer pattern of nerve stimulation from an implanted device could reduc |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06937385

**Registry title:** 0.5% Bupivacaine Lower Cervical Intramuscular Injection vs IV Medications for Headache Treatment  
**Conditions:** Headache, Migraine, Tension Headache, Occipital Neuralgia  
**Routing decision:** cheap (score 1): default cheap tier (score 1 < 4); 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure - Nerve block | Procedure - Nerve block |
| short_title | Bupivacaine injected into neck muscles to treat emergency room headaches | Numbing medicine injected into neck muscles versus IV medications for headache in the emergency department |
| goal | Determine whether a numbing medicine injected into neck muscles can relieve non-traumatic headache pain as well as standard IV medications in the emergency department. | Compare a numbing-medicine injection in the lower neck with standard IV medications for relieving headache pain in emergency department patients. |
| description | Emergency headache treatments often rely on IV medicines that can cause side effects such as drowsiness, movement problems and dependency, and many patients still do not get enough pain relief. Researchers hope a targeted neck injection could offer faster, longer-lasting relief with fewer side effects. | Emergency headache treatment often relies on several IV medications that can cause side effects, and many patients still do not get enough pain relief. Researchers hope a single neck injection could ease pain quickly with fewer side effects.} |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | misleading_category: category_label: "Procedure - Nerve block" |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | misleading_category: "category_label": "Procedure - Nerve block", unsupported_claim: "Researchers hope a single neck injection could ease pain quickly" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07316296

**Registry title:** Pharmacologically Modulating the Noradrenergic Arousal System to Reduce Freezing of Gait in Parkinson's Disease: a Multi-centre and Multi-modal Approach  
**Conditions:** Parkinson's Disease (PD), Freezing of Gait, Freezing of Gait Symptoms in Parkinson Disease  
**Routing decision:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Atomoxetine to reduce freezing of gait in people with Parkinson's disease | Atomoxetine medicine to reduce freezing of gait in people with Parkinson's disease |
| goal | Investigate whether atomoxetine, a medicine that boosts noradrenaline in the brain, can reduce freezing of gait in people with Parkinson's disease. | Determine whether the medicine atomoxetine can reduce freezing of gait, when the feet suddenly feel stuck, in people with Parkinson's disease. |
| description | Freezing of gait is a symptom of Parkinson's disease that makes it hard for people to start or keep walking. Researchers hope that targeting the brain's noradrenaline system with atomoxetine could reduce these freezing episodes and help explain what role noradrenaline plays in freezing. | Freezing of gait makes people with Parkinson's disease suddenly unable to step forward, which can lead to falls and loss of independence, and it is hard to treat today. Researchers hope that acting on the brain's noradrenaline system with this medicine could reduce freezing episodes and help them better understand why they happen. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | too_technical: Researchers hope that targeting the brain's noradrenaline system with atomoxetine could re |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | unsupported_claim: Freezing of gait makes people with Parkinson's disease suddenly unable to step forward, wh |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07418658

**Registry title:** Untreated Parkinson's Disease Work-up Assessing Resident Microbiota and Duodenal Barrier Function  
**Conditions:** Parkinson's Disease (PD)  
**Routing decision:** cheap (score 1): default cheap tier (score 1 < 4); 4 primary outcomes

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Studying gut changes in people with untreated Parkinson's disease | Gut changes and gut bacteria in people with Parkinson's disease who have not yet started treatment |
| goal | Understand how the gut changes in people with Parkinson's disease before any treatment starts, by comparing them with healthy people. | Understand how the gut lining and gut bacteria differ in people with Parkinson's disease who have not yet started treatment. |
| description | Many people with Parkinson's experience digestive problems, which may begin before movement symptoms appear, but how the gut is involved is not well understood. Researchers hope this study could improve understanding of early gut involvement in Parkinson's and inform future research. | Parkinson's disease is known to affect more than movement, but little is known about how it changes the gut before treatment begins. Researchers hope these findings could improve understanding of early gut involvement in Parkinson's and guide future research. |
| Haiku automatic flags (* = would escalate) | none | |
| Haiku AI check | unsupported_claim: Many people with Parkinson's experience digestive problems, which may begin before movemen |  |
| Sonnet automatic flags | | none |
| Sonnet AI check |  | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

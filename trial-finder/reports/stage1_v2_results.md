# Stage 1 card run, prompt v2

Run on 2026-12-30: `CARD_PROMPT=v2`, prompt version `7dbd194fe63c`, 104 trials. No rules or prompts were changed.
The judgments below are Claude's reading of the cards against the owner notes. They are not an owner review.

## Result in short

- 103 cards made, 1 trial excluded as cancer (NCT04904588). NCT06145841 failed in the full run and passed on a retry.
- Owner notes (27): 20 met, 4 partly met, 3 not met.
- Settled category rulings: 3 cards differ from a ruling, and 2 more differ from a category given in an owner note.
- 19 cards are marked `needs_review`. At the time of the run nothing held them back; `public_card()` now does (added after the run). The website in `web/` does not read card files yet, so none of these cards are on the site.
- Reported cost: $0.862 for the full run, $0.027 for the single-trial test and $0.003 for the retry, $0.89 in total. These are list-price calculations with an assumed cache-write price, not a billing figure, and they leave out the failed first attempt on NCT06145841.

## Review status (103 cards)

| Status | Cards |
|---|---|
| auto_passed | 53 |
| escalated_passed | 20 |
| needs_review | 19 |
| escalated_category_changed | 9 |
| audit_pending | 2 |

No 400 or 403 was seen on the single test. The script does not print or save the error for a failed trial, so the cause of the first failure on NCT06145841 is unknown. The retry was auto_passed.

## Owner notes

### Not met

| Trial | Note | What the card does |
|---|---|---|
| NCT07144904 | Dye during surgery patients already have: Procedure | Category is **Medicine**. "Scar-like tissue" no longer appears. Also needs_review (91 words). |
| NCT05624931 | Define "prep" | "PrEP" appears twice in the description without a definition. The description also ends in 174 invisible characters. |
| NCT07451093 | Now Observational study | Category is **Device**. The first draft said Observational study; the AI check objected and the stronger model changed it. |

### Partly met

| Trial | Note | What the card does |
|---|---|---|
| NCT07795554 | Keep the reduce-cravings idea | Title is clear. The idea that stimulation may reduce cravings is not explained; only a "food-craving task" is mentioned. |
| NCT07515638 | Avoid jargon | Mostly plain, but uses "biological markers". |
| NCT06951919 | Home-based programs in general, or this one? | Goal still asks about "home-based coaching" in general. |
| NCT07113548 | Say it tests this particular program | Goal says "a personalized online therapy program", which does not clearly say this particular one. |

### Met (20)

NCT06341517, NCT06647069, NCT06350110, NCT06849128, NCT07389473, NCT07780890, NCT05786196, NCT07369713, NCT06428188, NCT06937385, NCT06780046, NCT07114120, NCT07055113, NCT06699407, NCT07083531, NCT06213402, NCT07087678, NCT07316296, NCT07795125, NCT07301255.

Met, with a new wording problem:
- NCT05786196: the description says "it is the operation itself, not a surgery people would already be having", which reads like an internal rule.
- NCT06780046: no "die", but "experience deaths" is awkward.
- NCT07087678: "the type currently used in this unit" (wording from the record) and "which the record says".
- NCT07369713: needs_review for an extra paragraph.

## Category rulings

| Trial | Ruling | Card | First draft | |
|---|---|---|---|---|
| NCT06563310 | Therapy | Observational study | Procedure | Differs. This is an interventional trial with a sham arm. |
| NCT07505394 | Diagnostic research | Device | Diagnostic research | Differs after escalation |
| NCT07316049 | Diagnostic research | Procedure | Diagnostic research | Differs after escalation |
| NCT07786116 | Observational study | Observational study | | Matches |
| NCT06983769 | Device (proposed) | Device | | Matches |
| NCT06941441 | Lifestyle - Exercise | Lifestyle - Exercise | | Matches |
| NCT07228845 | open: Device proposed | Device | Device - Wearable | Matches the proposal |
| NCT05664854 | open: surgery tag proposed | Device | | Still open |

**Pattern to look at:** in NCT07451093, NCT07505394 and NCT07316049 the first draft had the ruled category, the AI check called it misleading (citing registry fields such as intervention or study type), and the final card moved away from it. The writer prompt says not to choose a category from the registry intervention type alone. The check also objected to "Supplement" on NCT07114120 and NCT06699407, where the final card kept the ruled category.

## Display examples (12)

All 12 are included in the writer prompt as examples, so this is not an independent test.

- Category matches on 10. NCT06617273: example says Surgery, card says Device. NCT06944522: example says Surgery - Stem cell therapy, card says Surgery - Cell therapy.
- Goals for feasibility studies say "practical" where the example states an effect (for example NCT06093477, NCT07188623, NCT07472712). This follows the v2 rule that the goal reflects the primary aim.
- Cards leave out the "why it matters" context in the examples (how current treatments fall short). v2 tells the writer not to add this unless the record does.
- NCT06682429 is needs_review (extra paragraph). NCT05573490 uses "randomized". NCT06423118 says "the record does not describe any direct benefit".

## Oversight trials (4)

These are not in the regression set, so there is no owner note to score. Cards carry no oversight information, and this run did not test the oversight flag.

| Trial | Card |
|---|---|
| NCT05018793 | Medicine - Stem cell therapy, auto_passed. Goal is about safety; no benefit is claimed. |
| NCT07226726 | Medicine, needs_review (`early_phase_goal_claims_effect_without_safety`). The goal does not say what is being evaluated. |
| NCT05985785 | Medicine - Cell therapy, escalated_passed. Compares pain against a steroid injection and mentions the sham incision. |
| NCT04904588 | No card: cancer is the primary condition. |

## Text defects in needs_review cards

The checks caught these and marked them, but the cards were still saved with the defects.

- NCT05624931: 174 invisible characters at the end.
- NCT07691411: ends with `||| ONLY_ONE_PARAGRAPH`.
- NCT07666412: ends with `::: ignore`.
- NCT06364644: ends with `ADI note: none.`
- NCT07568496: repeated sentences and missing spaces between them.

Hard flags left on final cards: stray characters or extra paragraphs 11, description too long 9, one each of "common" claim (NCT06213402, which looks like a false positive), hopes in an observational description (NCT06563310) and the early-phase goal (NCT07226726).

## Limits of this comparison

- The other regression entries have only a model preference ("sonnet better" and so on) from older cards. I skimmed those cards for defects but did not score them.
- I did not check every sentence of every card against its registry record.
- Card files are in `data/cards/` (git-ignored) in a temporary container. The appendix keeps their text.

## Appendix: card text

### NCT06341517
Procedure · auto_passed

**Non-invasive magnetic stimulation of the cerebellum to treat apathy in people with schizophrenia**

Goal: Investigate whether repeated magnetic stimulation of the cerebellum can reduce apathy in adults with schizophrenia.

Participants are assigned by chance to receive either active magnetic stimulation or a sham (imitation) treatment that does not deliver active stimulation. Stimulation is given through a magnetic coil held against the head, up to eight sessions a day for five days, and apathy (loss of motivation and interest, one of the negative symptoms of schizophrenia) is measured over 12 weeks. Researchers hope to learn whether this approach can reduce apathy in adults aged 18 to 65 with schizophrenia.

### NCT07795554
Procedure - Transcranial magnetic stimulation (TMS) · escalated_category_changed

**Magnetic brain stimulation for weight gain caused by antipsychotic medicine in schizophrenia**

Goal: Evaluate whether magnetic stimulation of the brain can reduce weight gain caused by antipsychotic medicines in people with schizophrenia.

Adults aged 18 to 60 are assigned by chance to real or sham (inactive) deep transcranial magnetic stimulation, which uses magnetic pulses on the head. Sessions are given 3 times a day for 10 days, each after a food-craving task, with weight and BMI checked up to day 42.

### NCT07821697
Device · escalated_passed

**Testing an under-the-scalp EEG recorder for seizures in adults with drug-resistant epilepsy**

Goal: Evaluate whether an EEG recorder placed under the scalp can detect seizures as well as standard brain electrodes in adults with drug-resistant epilepsy.

Adults with epilepsy that has not responded to medicines, who are already having standard electrode monitoring in hospital, also have a subgaleal EEG (a brain-wave recorder placed under the scalp skin) that only records. Researchers compare its recordings with the standard monitoring for up to 14 days. This is an early-phase study.

### NCT06647069
Medicine · auto_passed

**Early-stage safety and dose study of SAR448501 for lupus and rheumatoid arthritis**

Goal: Determine the most suitable dose of SAR448501 and whether it is safe for adults with lupus or rheumatoid arthritis.

This is an early-stage study of whether SAR448501, a bispecific antibody (a medicine designed to attach to two different targets), is safe. Everyone receives the medicine, and groups of participants receive different dose levels so researchers can compare them. Treatment lasts 71 days, and each person is followed for at least about 13 months, with researchers checking side effects, blood and heart tests, and early signs of response.

### NCT06350110
Medicine - Cell therapy · auto_passed

**CAR-T cell therapy for lupus that has not responded to other treatment**

Goal: Determine the highest dose of CAR-T cell therapy that people with hard-to-treat systemic lupus erythematosus can safely tolerate.

Participants first receive two chemotherapy medicines through a vein to prepare the body, then an infusion of CAR-T cells, which are the person's own immune cells modified in a laboratory to target certain B cells (immune cells involved in lupus). Some people who respond well and have enough cells available may receive 2 or 3 additional doses. Researchers will record side effects over the first 28 days at three dose levels.

### NCT06849128
Therapy · auto_passed

**NeuroReAlign therapy to improve thinking skills in people who had a stroke**

Goal: Investigate whether NeuroReAlign Therapy improves thinking skills compared with conventional cognitive training in stroke survivors.

Participants are randomly assigned (by chance) to either NeuroReAlign Therapy or conventional cognitive training. NeuroReAlign combines treadmill and balance training, sensory stimulation, cognitive exercises and motivation, while conventional training uses paper, computer and therapist-guided thinking exercises; both last 45 minutes, three times a week, for 4 weeks. Thinking skills are tested before and after the 4 weeks, and the study is open to adults aged 18 to 70 who had a stroke more than 6 months ago and can walk independently.

### NCT07389473
Diagnostic research · auto_passed

**Virtual reality headset eye test for adults taking long-term psychiatric medication**

Goal: Evaluate whether a virtual reality headset can detect eye movement patterns linked to long-term use of psychiatric medications.

Adults aged 18 to 65 who have taken a prescribed psychiatric (psychotropic) medicine for more than 3 months, and a comparison group of similar adults who do not take these medicines, have their eye movements measured with a headset. The measurements use eye tests in a virtual environment and take place over one day.

### NCT07144904
Medicine · needs_review

**Fluorescent dye to help find the ureter during robotic surgery for advanced endometriosis**

Goal: Evaluate whether a fluorescent dye helps surgeons identify the ureter and shorten operating time in robotic surgery for advanced endometriosis.

People already having robot-assisted surgery for advanced endometriosis take part. A temporary thin tube (stent) is placed in the ureter, the tube that carries urine from the kidney to the bladder, on one side chosen by chance, and a glowing dye is passed through it so the ureter shows up under special imaging. The other side is found with standard viewing, so each person is compared with themselves. Researchers will measure operating time on each side and follow participants for up to 6 weeks for ureter, bladder or surgical complications.

### NCT06605963
Medicine - Immunotherapy · auto_passed

**PPV-06 immunotherapy injections for pain in inflammatory knee osteoarthritis**

Goal: Investigate whether PPV-06 immunotherapy can reduce knee pain and improve function in people with inflammatory knee osteoarthritis.

PPV-06 is designed to prompt the body to make antibodies against interleukin-6 (IL-6), a molecule involved in inflammation. Participants are randomly assigned by chance to receive either PPV-06 or a placebo (an inactive substitute) as six injections under the skin over about two years. Throughout the study, participants complete pain and physical function questionnaires and have MRI scans, blood tests and safety checks.

### NCT07780890
Diagnostic research - Imaging · auto_passed

**Brillouin eye scan to measure corneal water content in healthy people and eye patients**

Goal: Develop a Brillouin eye scan to measure water content in eye tissues of healthy people and patients.

This study tests a Brillouin eye scanner, a research device that measures water content in the cornea (the clear front layer of the eye) and other eye tissues. Healthy volunteers with normal eyes and people with certain eye conditions, such as glaucoma, dry eye disease, keratoconus or previous LASIK surgery, will each have one imaging session lasting about 1 to 2 hours. Researchers hope the scan could eventually help detect and manage corneal and other eye conditions more precisely.

### NCT05786196
Surgery · auto_passed

**Eye surgery using one of two devices for mild to moderate open-angle glaucoma**

Goal: Compare whether two devices for standalone canaloplasty lower eye pressure in people with mild to moderate glaucoma.

Participants are randomly assigned (by chance) to have canaloplasty surgery with either the iTrack Advance device or the OMNI Surgical System. The surgery widens the eye's drainage channel (Schlemm's canal) using a thin tube and a gel, and it is the operation itself, not a surgery people would already be having. Eye pressure is measured at each visit over 12 months.

### NCT07369713
Procedure - Transcranial magnetic stimulation (TMS) · needs_review

**Accelerated magnetic brain stimulation for teenagers with depression**

Goal: Evaluate whether a larger study of accelerated magnetic brain stimulation for depression in teenagers is practical, and how safe and acceptable it is.

Teenagers aged 12 to 18 with major depression receive 50 sessions of magnetic stimulation over 10 days, or sham (inactive) stimulation that feels similar. Participants are randomized (assigned by chance) to one of three groups: stimulation at a target chosen from their own MRI brain scan, stimulation at a standard target, or sham stimulation. Depression symptoms are checked after treatment and at 1 and 3 months, and participants continue their usual psychiatric medicines throughout.

This is a pilot study, meaning a small first step to help plan later larger trials.

### NCT07515638
Observational study · auto_passed

**Following adults with rheumatoid arthritis, lupus or systemic sclerosis, and healthy volunteers, over time**

Goal: Understand how autoimmune diseases differ biologically from good health by following patients and healthy volunteers over time and studying their samples.

Adults with rheumatoid arthritis, lupus (systemic lupus erythematosus) or systemic sclerosis, and healthy adult volunteers, are followed for up to 5 years at one hospital in Montpellier, France. No treatment is given. Participants give blood samples, fill in questionnaires about health, lifestyle and environment, and have eye or small blood vessel examinations; stool, urine, saliva and tissue biopsies are optional. Researchers want to learn which biological markers separate people with these diseases from people without them.

### NCT06951919
Therapy - Talk therapy · auto_passed

**Home-based problem-solving therapy for thinking and memory problems in people with multiple sclerosis**

Goal: Investigate whether home-based coaching improves quality of life and thinking in people with multiple sclerosis and memory problems.

Participants have one-on-one sessions, mostly by video and telephone, with a certified cognitive coach over about 6 months. The program is based on problem-solving therapy (a talk-based approach to working through everyday difficulties) and includes mindfulness or relaxation training, short homework tasks, and a daily diary on a smartphone app. One group starts right away and the other starts after a 3-month wait, and caregivers may optionally join some sessions and complete questionnaires about their own wellbeing.

### NCT06364644
Lifestyle - Exercise · needs_review

**Support program and exercise to protect the heart in adults with type 2 diabetes and obesity**

Goal: Determine whether a support program with problem-solving training, health worker help and exercise improves fitness more than education and a YMCA membership alone.

Participants are randomly assigned to one of two 6-month programs. One group gets group problem-solving sessions, community health worker support and exercise with a coach at a YMCA. The other gets a YMCA membership and monthly newsletters. Fitness is measured by how far people walk in 6 minutes.

The study is for adults aged 30 to 70 with low socioeconomic status, type 2 diabetes, obesity and early heart changes, but no heart failure diagnosis.

 ADI note: none.

### NCT06428188
Medicine - Cell therapy · auto_passed

**CAR-T cell therapy for autoimmune diseases that have returned or not responded to treatment**

Goal: Evaluate whether CAR-T cell therapy aimed at two targets is safe for people with autoimmune diseases such as lupus or Sjogren's syndrome.

CAR-T cells are a person's own immune cells that have been modified in a laboratory to target specific cells in the body. Participants first receive two chemotherapy medicines through a vein over a few days, then an infusion of the CAR-T cells; some may receive 2 or 3 more doses. This is an early-stage study where everyone receives the CAR-T treatment, and researchers will also look at how the disease changes afterwards.

### NCT07858123
Medicine · auto_passed

**New asthma inhaler compared with Seretide in teenagers with uncontrolled asthma**

Goal: Determine whether a new three-drug asthma inhaler improves lung function compared with Seretide in teenagers with asthma.

Teenagers aged 12 to 17 whose asthma is not well controlled, despite medium-dose inhaled steroids with a long-acting bronchodilator, will be assigned by chance to use either the new inhaler or Seretide, an approved asthma inhaler, for about 52 weeks. The new inhaler combines an inhaled steroid with two medicines that open the airways. Participants will have breathing tests and complete questionnaires about asthma control and quality of life during the study.

### NCT05624931
Therapy - Talk therapy · needs_review

**Brief talk therapy to help pregnant women keep taking HIV prevention medicine**

Goal: Evaluate whether a short talk therapy program for pregnant women with depression or traumatic stress is practical and acceptable to support taking HIV prevention medicine.

The program is about four talk therapy sessions using cognitive behavioral therapy (CBT) skills, added to antenatal care at a clinic in Cape Town. It is compared, by chance assignment, with usual antenatal care plus information about PrEP and a referral to psychological services. Researchers will also look at how well women keep taking PrEP.

This study is for HIV-negative pregnant women aged 15 and over.

### NCT07603063
Observational study · auto_passed

**Postpartum depression and body image concerns in new mothers who use social media**

Goal: Understand whether postpartum depression is linked to body image concerns, self-objectification and social media appearance comparison in women after childbirth.

Participants are women aged 18 or older, between 4 weeks and 12 months after giving birth, who seek care at an obstetrics department. They answer online questionnaires about their mood, how they view their body, and how they use social media. The study does not give any treatment. Researchers want to learn how these experiences relate to one another in this group.

### NCT06937385
Medicine · auto_passed

**Neck injection of numbing medicine versus intravenous medicines for non-traumatic headache**

Goal: Investigate whether a neck injection of numbing medicine (bupivacaine) can relieve non-traumatic headache as well as intravenous medicines.

Adults who come to the emergency department with a non-traumatic headache are randomly assigned by chance to receive either bilateral injections of numbing medicine into the neck muscles near the sixth and seventh neck vertebrae, or intravenous medicines chosen by their physician. Because the study is open-label, participants and staff know which treatment is being given. Pain is rated on a 0 to 10 scale at 30 minutes and 24 hours after treatment, along with emergency department length of stay and the need for additional medicines.

### NCT07418658
Observational study · auto_passed

**Gut changes in people with untreated Parkinson's disease**

Goal: Investigate whether the gut lining and gut bacteria differ in people with untreated Parkinson's disease compared with healthy controls.

Researchers are comparing people with untreated Parkinson's disease, meaning those who have not started Parkinson's medication, with healthy volunteers of similar age. Participants give a stool sample at home, swallow small markers so an X-ray can show how long food takes to pass through the gut, complete questionnaires, and attend one clinic visit with an X-ray, clinical assessment and blood sample, with an optional camera test of the upper gut and small tissue samples also offered.

### NCT04897334
Procedure · auto_passed

**Brain stimulation plus memory exercises for thinking problems after a stroke**

Goal: Determine whether brain stimulation combined with thinking exercises improves thinking skills in people recovering soon after a stroke.

Participants have 5 daily 20-minute sessions of transcranial direct current stimulation (tDCS), in which a small electrical current is delivered through electrodes on the scalp, while doing a letter memory task. Half receive real stimulation and half receive sham (inactive) stimulation, assigned by chance, where the current switches off after a short time. Thinking tests are done before and after the sessions and again in the months that follow.

### NCT07028216
Lifestyle - Meditation · auto_passed

**Mindful self-compassion classes for anxiety or depression, in person versus by video**

Goal: Compare in-person and video-conference Mindful Self-Compassion classes for reducing anxiety and depression in adults with these conditions.

Participants are randomly assigned by chance to one of two groups: a weekly 8-week Mindful Self-Compassion class held in person, or the same class held by video conference. Each class lasts about 2 hours and is taught in a group setting, and the course teaches mindfulness meditation skills to help people build self-compassion. Anxiety and depression symptoms are measured with questionnaires at 8 weeks.

### NCT07736079
Observational study · auto_passed

**Blood levels of preptin (a peptide made with insulin) in women with polycystic ovary syndrome (PCOS)**

Goal: Investigate whether blood preptin levels differ in women with polycystic ovary syndrome (PCOS) and how they relate to insulin resistance.

Women aged 18 to 45 with PCOS will be compared with women who have similar complaints but do not meet the criteria for PCOS. Researchers will measure preptin, a small protein released alongside insulin, in a blood sample (serum), and will also look at insulin resistance (when the body responds less well to insulin). The study aims to learn whether preptin levels differ between the two groups and whether they are linked to insulin resistance.

### NCT07596680
Medicine - Cell therapy · auto_passed

**Donor-made CAR-T cell therapy for adults with autoimmune diseases such as lupus**

Goal: Evaluate whether a universal CAR-T cell treatment is safe and can help adults with several autoantibody-related autoimmune diseases.

This is an early-stage study of a CAR-T cell treatment, in which immune cells are engineered to target two proteins (CD19 and BCMA) found on certain immune cells. Participants first receive chemotherapy medicines (fludarabine and cyclophosphamide) to lower their own immune cells, then one infusion of the CAR-T cells into a vein. The study includes adults aged 18 to 70 with lupus, systemic sclerosis, ANCA-associated vasculitis, inflammatory muscle disease or Sjögren's syndrome, and follows them for 2 years.

### NCT07932145
Medicine · auto_passed

**Early eplerenone versus standard treatment for low-renin high blood pressure**

Goal: Investigate whether early eplerenone lowers blood pressure more than standard treatment in adults with low-renin high blood pressure.

Participants will be randomly assigned by chance to start either eplerenone, a medicine that acts on a hormone receptor involved in salt and fluid balance, or telmisartan, the standard starting medicine in this study. Other blood pressure medicines such as amlodipine, hydrochlorothiazide and doxazosin may be added as needed to reach a target below 140/90 mmHg, and treatment lasts 24 weeks with clinic visits and remote follow-up. Researchers hope the early eplerenone approach may lower blood pressure more and reduce the number of medicines needed.

### NCT05552547
Diagnostic research · escalated_category_changed

**Home blood pressure checks to detect high blood pressure in African American teens**

Goal: Evaluate whether blood pressure measured at home can identify high blood pressure in African American teens as well as 24-hour monitoring.

Teens aged 13 to 18 measure their own blood pressure at home twice a day for three days, and also wear a blood pressure monitor for 24 hours. Researchers compare the results of the two methods. A small group of teens and parents will also be invited to short telephone interviews about their experience with both methods.

### NCT06780046
Observational study · auto_passed

**Following people with severe chronic obstructive pulmonary disease (COPD) in Brazil over one year**

Goal: Understand how often people with severe COPD in Brazil are hospitalized, have flare-ups or experience deaths.

Adults with severe or very severe COPD who are followed at participating hospitals across Brazil will be followed for 12 months. The study does not give any treatment; it records hospital stays, flare-ups, vaccinations and deaths, with in-person visits at the start, 6 and 12 months and remote consultations at 3 and 9 months. Researchers want to learn more about this group in Brazil, where the record notes there is no national data on it.

### NCT07114120
Supplement - Herbal medicine · escalated_passed

**Bailing Capsules and Guben Kechuan Granules added to standard care for stable bronchiectasis**

Goal: Determine whether adding Bailing Capsules and Guben Kechuan Granules to standard treatment reduces flare-ups in adults with stable bronchiectasis.

Participants are assigned by chance to take the capsules (four at a time) and the granules (one bag at a time), each three times a day for 24 weeks, alongside standard Western medical treatment, or to have standard treatment alone. Flare-ups (acute exacerbations) are worsening of symptoms such as cough. Participants visit the clinic for checkups and tests at 4, 12, 24 and 48 weeks and keep a diary of their symptoms. The study also looks at the safety of the combination.

### NCT06832735
Observational study · audit_pending

**Quality of life in women with polycystic ovary syndrome (PCOS) attending clinics in Sohag, Egypt**

Goal: Understand how polycystic ovary syndrome affects women's quality of life and which factors influence it, in women aged 18 to 45.

Participants will complete the Polycystic Ovary Syndrome Questionnaire (PCOSQ), which asks 26 questions about emotions, body hair, weight, infertility and menstrual problems. Information from their medical charts will also be collected. The study is run at Sohag University Hospital and includes women visiting its gynecology and clinical nutrition clinics.

### NCT07055113
Therapy - Physical therapy · escalated_passed

**Online physical therapy at home for hip or knee arthritis in rural areas**

Goal: Compare whether one-on-one or group virtual physical therapy at home better helps rural adults manage hip or knee osteoarthritis.

Everyone first continues usual arthritis care for 12 weeks, then is randomly assigned (by chance) to 12 weeks of video-call physical therapy, either one-on-one or in a group of 4-5 people. Both programs include education, exercises with resistance bands, goal setting and step-count goals. Questionnaires are completed for up to 12 months afterwards.

### NCT07113548
Therapy - Talk therapy · auto_passed

**Personalized online cognitive behavioral therapy (CBT) for adults with mild to moderate depression**

Goal: Determine whether a personalized online therapy program reduces mild to moderate depression more than standard online therapy.

Participants complete a 12-week online program based on cognitive behavioral therapy (CBT), a talk-based approach that helps people change unhelpful thoughts and behaviors, delivered through an app. The program is tailored to each person's symptoms and can include weekly written feedback from a psychologist, while the comparison group uses a standard online CBT program that follows the same order for everyone. Depression scores are measured with a questionnaire at the start, after treatment, and at 3, 6 and 12 months.

### NCT06699407
Supplement - Herbal medicine · escalated_passed

**Qishenyiqi dripping pills for long-term heart failure after a heart attack**

Goal: Investigate whether Qishenyiqi dripping pills can improve changes in the heart's size and shape in people with heart failure after a heart attack.

Participants are randomly assigned (by chance) to take either Qishenyiqi dripping pills, a Chinese medicine, or a placebo (a look-alike with no active ingredient). They take one bag three times a day for 12 months. Researchers will measure the heart's size and function and record heart-related problems and safety over that time.

### NCT07083531
Observational study · escalated_passed

**Bone health, muscle function and frailty in older women with sickle cell trait**

Goal: Understand whether sickle cell trait is linked to bone thinning, reduced muscle function and frailty in older women of African descent.

Women aged 50 or older who no longer have periods are compared, with and without sickle cell trait (an inherited blood trait). Participants give a blood sample, have a bone and muscle scan (DEXA), complete questionnaires, and do walking and physical performance tests. No treatment is given.

### NCT06213402
Observational study · needs_review

**European patient registry for rare inherited anaemia disorders such as sickle cell disease and thalassemia**

Goal: Understand how common rare anaemia disorders are in Europe, and how patients are diagnosed, managed and treated, by collecting health record data.

Researchers will collect clinical and laboratory information from the electronic health records of people with rare anaemias (low red blood cell conditions), such as sickle cell disease, thalassemia, pyruvate kinase deficiency and red blood cell membrane disorders. Participants are already having regular follow-up at health centers in the European Union, and the study gives no treatment. Data covers up to 15 years, including past and future records, and researchers also want to describe diagnosis delays and survival.

### NCT07087678
Surgery · auto_passed

**Implanted nerve stimulator for chronic migraine, comparing two stimulation settings**

Goal: Compare two stimulation settings of an implanted nerve stimulator for reducing headache days in chronic migraine.

Participants keep a headache diary, have the device implanted in an operation, and are randomly assigned (by chance) to either tonic stimulation, the type currently used in this unit, which causes a noticeable tingling sensation (paraesthesia), or BurstDR microdosing, which the record says is not noticeable. After three months the number of moderate to severe headache days is compared, and people who do not respond may switch to the other type, with follow-up continuing for one year and an optional check at two years.

### NCT07316296
Medicine · escalated_passed

**Atomoxetine to reduce freezing of gait in people with Parkinson's disease**

Goal: Determine whether the medicine atomoxetine can reduce freezing of gait, when walking suddenly stops, in people with Parkinson's disease.

Participants take a single dose of atomoxetine and a single dose of a placebo (a capsule with no medicine) on two visits one week apart, in a random order. Researchers measure walking and brain activity with an MRI scan, and participants fill in questionnaires about anxiety, stress and quality of life. The study also looks at what role noradrenaline, a chemical messenger in the brain, plays in freezing of gait.

### NCT07795125
Medicine · auto_passed

**Rimegepant capsules to test whether they relieve pelvic pain from endometriosis**

Goal: Investigate whether rimegepant capsules can reduce pelvic pain in women with endometriosis, compared with a placebo.

Women aged 18 to 45 with moderate-to-severe endometriosis pain will be assigned by chance to take either rimegepant 75 mg or a matching placebo capsule every other day for 12 weeks. Participants will record their pain each day in an electronic diary on a 0 to 10 scale, and will attend clinic visits and do pregnancy tests during the study.

### NCT07301255
Medicine · auto_passed

**ENV-294 tablets for moderate-to-severe asthma in adults, taken alongside usual inhaled treatment**

Goal: Investigate whether the ENV-294 tablet is safe and may help control moderate-to-severe asthma in adults.

Participants are randomized (assigned by chance) to take either ENV-294 or a placebo (a look-alike tablet containing no active drug) by mouth once a day for 12 weeks, while continuing their usual inhaled steroid and long-acting bronchodilator medicines. Screening can take up to 28 days before the study starts. The main focus is on side effects, and the study also measures drug levels in the blood and changes in asthma control and lung function.

### NCT07451093
Device · escalated_category_changed

**Safety of virtual reality headsets for people with epilepsy**

Goal: Determine whether wearing a virtual reality headset increases seizure risk in teenagers and adults with epilepsy.

Participants aged 13 and older wear a virtual reality headset for three 15-minute sessions while their brain activity is recorded with video EEG (a test that records electrical activity in the brain). The sessions are: display off, display on without hand controllers, and display on with hand controllers. Neurologists count seizure-type patterns in the brain recording (called epileptiform discharges) and compare them across the sessions.

### NCT07909200
Procedure · escalated_passed

**Brain stimulation through the scalp for adults with generalized anxiety disorder**

Goal: Determine whether stimulating one of two deep brain areas can reduce anxiety in adults with generalized anxiety disorder.

Electrodes on the scalp deliver electrical currents (temporal interference stimulation) aimed at the right amygdala, the right bed nucleus of the stria terminalis (BNST), or a sham version with no effective current. Participants are assigned by chance and have three 20-minute sessions a day for 7 days, with follow-up visits up to week 8.

### NCT07121712
Procedure · escalated_passed

**Magnetic brain stimulation for adults with generalized anxiety disorder**

Goal: Evaluate whether magnetic stimulation of a specific brain area can reduce anxiety in adults with generalized anxiety disorder.

Participants are randomly assigned to real or sham (inactive) magnetic stimulation, given three times a day for seven days. An MRI scan guides where the stimulation is placed. Anxiety questionnaires and brain scans are done before and after, with a symptom check two weeks later.

### NCT06563310
Observational study · needs_review

**Brain-scan feedback and emotion regulation in young adults with anxiety**

Goal: Understand how seeing feedback on one's own brain activity during a brain scan affects brain activity and emotional reactions in young adults with anxiety.

Participants aged 18 to 24 have four visits over about a month, including one MRI brain scan. During the scan they see either real feedback on their brain activity or sham feedback that looks similar but does not reflect their brain signal. Researchers measure brain activity and how negatively people rate emotional images, and participants also complete questionnaires and interviews.

The researchers hope this will help them understand the brain areas involved in emotion regulation.

(Participants are assigned by chance to real or sham feedback.)

### NCT07015996
Medicine · needs_review

**Tezepelumab added to peanut oral immunotherapy for people aged 12 to 55 with peanut allergy**

Goal: Evaluate whether adding tezepelumab to peanut oral immunotherapy helps people with peanut allergy keep tolerating peanut after treatment stops.

Participants are randomized (assigned by chance) to receive injections of either tezepelumab or a placebo (an injection with no active medicine). They first have injections alone for 8 weeks, then start peanut oral immunotherapy, which means eating small, slowly increasing amounts of peanut protein, for 56 weeks while injections continue every 4 weeks. After all treatment stops, there is a 12-week period, followed by a peanut food challenge to see how much peanut they can eat without symptoms. Neither participants nor the study team know who gets which injection, and safety is also monitored.

### NCT06256146
Lifestyle - Nutrition · needs_review

**Gentler oral immunotherapy protocols for peanut, milk and egg allergy in children and young adults**

Goal: Compare whether lower-dose or cooked-food oral immunotherapy protocols cause fewer allergic reactions than a standard high-dose protocol in people with peanut, milk or egg allergy.

Oral immunotherapy means eating small, gradually increasing amounts of the food a person is allergic to, every day, to help the body get used to it. Participants aged 2 to 40 are assigned by chance to one of three approaches: a standard high-dose protocol, a lower-dose protocol, or a protocol that starts with cooked or processed forms of the food (muffins for egg and milk, peanut puffs for peanut) before moving to the plain food. Researchers will track allergic reactions and how well each approach works over about 3 years.

### NCT03936998
Medicine · needs_review

**VE416 bacteria capsules with peanut oral immunotherapy for peanut allergy in ages 12 to 55**

Goal: Evaluate whether VE416 capsules, taken with an antibiotic alongside peanut oral immunotherapy, are safe and help people with peanut allergy tolerate peanut.

Everyone in the study receives low-dose peanut oral immunotherapy (small, regular amounts of peanut protein taken by mouth). Participants are assigned by chance to take VE416 (capsules of dormant, or inactive, bacteria) and the antibiotic vancomycin either before or during the immunotherapy, or to take matching placebos (capsules with no active medicine) instead. Neither participants nor the study team know who gets which. The study includes a 5-day antibiotic course and 6 weeks of capsules, with follow-up for up to about a year, and researchers will check side effects and how much peanut protein participants can tolerate in food challenges. Researchers hope the bacteria will help the body respond better to peanut immunotherapy.

### NCT07913074
Medicine · auto_passed

**New pregabalin eye drops for glaucoma or high eye pressure**

Goal: Evaluate whether pregabalin eye drops lower eye pressure as well as timolol eye drops in adults with glaucoma or high eye pressure.

Participants are randomly assigned (by chance) to use one of three strengths of pregabalin eye drops or timolol eye drops in the study eye for 28 days. Pregabalin is used once a day in the morning, with a matching drop without medicine in the evening, and timolol is used twice a day. Eye pressure, eye health and side effects are checked throughout, and researchers hope to learn which strength of pregabalin is most suitable for future studies.

### NCT07505394
Device · escalated_category_changed

**App-guided medicine adjustment to prevent impulse control problems in Parkinson's disease**

Goal: Investigate whether an app that guides neurologists' medicine adjustments can prevent impulse control problems in people with Parkinson's disease.

Adults with Parkinson's disease who take dopamine agonist medicines are assigned by chance to one of two groups. In one, the neurologist adjusts treatment using the app's recommendation and makes the final decision. In the other, the neurologist adjusts treatment using usual clinical judgment and guidelines. Impulse control problems include behaviors such as gambling, compulsive shopping or eating. Participation lasts 3 years, with clinic visits about every 9 months and questionnaires and scales that check for these behaviors.

### NCT06481540
Device · escalated_category_changed

**App feedback during breathing muscle training to strengthen cough in Parkinson's disease**

Goal: Determine whether app-based visual feedback during breathing muscle training improves cough strength in people with Parkinson's disease.

Everyone trains at home with a breathing muscle trainer, doing five sets of five forceful breaths out, five days a week for 8 weeks, then at least two days a week for 16 more weeks. People are randomized (assigned by chance) to train with or without the SpiroGym app, and cough strength is measured at the start, at 8 weeks and at 24 weeks. Researchers hope the app's visual feedback leads to a bigger improvement in cough strength.

### NCT07715266
Device · auto_passed

**NOX-01 eye drops for dry eye after cataract surgery**

Goal: Evaluate whether NOX-01 eye drops are well tolerated by people with dry eye before and after cataract surgery.

Participants are people who are already having cataract surgery and have mild to moderate dry eye. Everyone uses NOX-01 drops, one drop in the operated eye four times a day for 84 days (12 weeks), and eye symptoms and eye tests are checked before and after surgery. NOX-01 is a preservative-free lubricant that is not yet CE-marked (the European mark for medical devices).

### NCT07917052
Therapy · escalated_category_changed

**Spouse support, education and remote check-ins during heart failure rehabilitation**

Goal: Investigate whether spouse support, education and remote monitoring can improve self-care and physical activity in people with heart failure in cardiac rehabilitation.

Everyone takes part in routine cardiac rehabilitation for 12 weeks. Half also set goals with a nurse and their spouse, get face-to-face and video lessons, and have weekly check-ins by WhatsApp and phone. Self-care and physical activity are measured at the start, week 6 and week 12.

### NCT06664073
Observational study · auto_passed

**Testing the HEARTRISK6 risk scale in emergency department patients with acute heart failure**

Goal: Determine whether the HEARTRISK6 scale predicts short-term serious outcomes in emergency patients with acute heart failure.

Participants are people who come to the emergency department with acute heart failure, a sudden worsening of heart failure symptoms such as breathlessness or fatigue. Supervised cardiology residents assess them within 24 hours of emergency treatment, and routine blood tests, cardiac troponin blood tests and an ECG (heart tracing) are collected. Researchers want to learn how well the HEARTRISK6 scale, a score developed in American and Canadian populations, predicts serious outcomes over one month in Egyptian patients.

### NCT06772194
Observational study · escalated_passed

**Following adults in Taiwan after a stroke to track repeat strokes and disabilities**

Goal: Understand how often people in Taiwan have another stroke and what disabilities they develop in the year after a stroke.

Adults who have recently had a stroke are followed for 12 months, with visits at the start, 3 months and 12 months. Participants complete questionnaires and assessments on movement, swallowing, thinking, mood, seizures and quality of life (about 40 minutes each), give a blood sample, and have brain MRI scans at the start and at 12 months. Researchers will record any new stroke and look at risk factors for post-stroke disabilities. No treatment is given as part of the study.

### NCT07363603
Medicine · auto_passed

**Antisense medicine (Tianasen) for children with GNAO1 encephalopathy, epilepsy and movement disorders**

Goal: Evaluate whether an antisense medicine given by spinal injection is safe and reduces seizures and movement episodes in children with GNAO1 encephalopathy.

This is an early-stage study and the first time this medicine, Tianasen, is given to people. Children aged 1 to 14 with a specific GNAO1 gene change all receive the medicine as an injection into the fluid around the spinal cord (intrathecal), with the dose raised every 2 weeks over about 12 months. Participants have frequent neurological checks, biomarker tests and safety monitoring, and researchers will use the results to choose the right dose and decide how the study continues.

### NCT05664854
Device · auto_passed

**Nerve cuff electrodes to map vagus nerve fibres during epilepsy stimulator surgery**

Goal: Investigate how nerve fibres in the human vagus nerve are arranged, using cuff electrodes that stimulate and image.

People who are already having an operation to insert a vagus nerve stimulator for epilepsy may take part. During this operation, nerve cuff electrodes are placed around the exposed vagus nerve in the neck, and for about 30 minutes they are used to stimulate groups of nerve fibres and record responses such as heart rate, breathing and the electrocardiogram (ECG, a recording of the heart's electrical activity). Electrical impedance tomography (EIT) is also used, which builds images of activity within the nerve from electrical measurements taken at electrodes around it.

### NCT07228845
Device · escalated_category_changed

**3D-printed ear tips for hearing aids in adults with hearing loss**

Goal: Evaluate whether 3D-printed ear tips for hearing aids are as comfortable and sound as good as standard ear tips in adults with hearing loss.

Adults with hearing loss in both ears wear hearing aids fitted with three kinds of custom ear tips (two 3D-printed in-house and one made by a third-party manufacturer), each for about 1 week, in an order assigned by chance. Comfort is measured with a questionnaire and sound in the ear canal is checked with a small microphone. The study also compares how long each type takes to make and what it costs.

### NCT05775367
Surgery · escalated_passed

**Cochlear implant surgery for infants and toddlers who are deaf in one ear**

Goal: Evaluate whether cochlear implants are safe and effective for infants and toddlers who are deaf in one ear.

Children in the study group have a cochlear implant (a device placed by surgery that gives access to sound) and are followed until age five, with hearing, speech and language tests. Researchers compare their results at age five with children who have typical hearing and children with one-sided deafness and no implant.

### NCT06394310
Procedure · auto_passed

**Dry needling to reduce leg muscle stiffness in people with multiple sclerosis**

Goal: Investigate whether dry needling reduces leg muscle stiffness in people with multiple sclerosis.

Spasticity means muscle tightness and stiffness. Participants are randomly assigned (by chance) to either dry needling, which uses thin needles like those used in acupuncture placed into targeted muscles such as the calf muscles, or a sham (imitation) version of the procedure, with three sessions given once a week over three weeks. Muscle stiffness is measured with the Modified Ashworth scale, which rates stiffness from 0 to 4, and researchers hope dry needling may also help balance and walking.

### NCT07333196
Observational study · auto_passed

**Long-term observation of people with neurological autoimmune disorders such as multiple sclerosis**

Goal: Understand how neurological autoimmune disorders progress over time in people followed for up to 10 years.

Participants are followed for up to 10 years, with their condition checked through clinical assessments of nerve, brain, muscle and daily-life function, along with relapses and side effects. No study treatment is assigned; any treatment is based on each participant's own needs. Researchers will also measure disease-related antibodies, cytokines and immune cells to learn more about these conditions.

### NCT07526493
Medicine - Cell therapy · auto_passed

**Donor-derived engineered immune cells for relapsed autoimmune diseases of the nervous system**

Goal: Evaluate whether an engineered immune cell treatment is safe for adults with autoimmune diseases of the nervous system that have returned or not responded to treatment.

Participants first receive two chemotherapy medicines (cyclophosphamide and fludarabine) over several days, then an infusion of engineered immune cells made from donor cells. This is an early-stage, open-label study (everyone receives the treatment and knows it), and different groups of people may receive different doses. Researchers will watch for side effects for 12 months and also measure how the cells behave in the body. The conditions include multiple sclerosis, myasthenia gravis and neuromyelitis optica spectrum disorder, among others.

### NCT04123314
Medicine - Psychedelic · auto_passed

**Psilocybin for depression in people with mild cognitive impairment or early Alzheimer's**

Goal: Evaluate whether psilocybin can reduce depression symptoms in people with mild cognitive impairment or early Alzheimer's disease.

This small early-stage study includes up to 20 people with mild memory problems or early Alzheimer's disease who also have depression. Over an 8-week course, participants receive weekly psychological support and two psilocybin sessions, with follow-up for up to 6 months, and because everyone receives the treatment (an open-label design), mood changes will be tracked through interviews with participants and a close friend or family member. Researchers hope to learn whether depression improves and whether quality of life also changes.

### NCT06090591
Observational study · auto_passed

**Long-term follow-up of heart patients treated at one hospital in Croatia**

Goal: Understand how adults treated for heart rhythm problems, heart failure, heart attacks and blood clots do over many years of follow-up.

This registry follows adults treated in one hospital's cardiology department, including people with acute coronary syndrome (sudden reduced blood flow to the heart), heart failure, irregular heart rhythms, blood clots in the lungs or veins, and those who had a heart valve or heart rhythm device implanted. Researchers will collect information on health status, routine blood test results and major heart-related events such as bleeding complications and deaths, for up to 10 years. The study does not assign any treatment; participants receive the care they would have had anyway.

### NCT06500988
Device · escalated_passed

**Digital program to help people manage atrial fibrillation, including after catheter ablation**

Goal: Evaluate whether a digital program helps people with atrial fibrillation stay free of abnormal heart rhythms after catheter ablation.

Participants are assigned by chance (randomized) to either a multi-part digital program or their care team's usual care. The program is designed to help people learn about atrial fibrillation management, follow recommended treatments and lifestyle changes, and get guidance during atrial fibrillation episodes. Researchers will follow participants for up to a year, looking at irregular heart rhythm episodes after catheter ablation (a procedure on the heart to treat abnormal rhythm), quality of life and the time spent in atrial fibrillation.

### NCT06631287
Medicine · escalated_passed

**Baricitinib tablets for thinking and physical symptoms in people with Long COVID**

Goal: Determine whether baricitinib improves thinking and memory function in adults who have Long COVID.

Participants take either baricitinib, a tablet that blocks a signaling pathway (the Janus kinase pathway) involved in inflammation, or a matching placebo (a capsule with no active medicine) once a day for 24 weeks. Neither participants nor researchers know who gets which. Researchers will also look at physical function, exercise capacity, breathlessness, quality of life and overall symptoms, with follow-up to 12 months.

### NCT04362150
Observational study · auto_passed

**Long-term effects of COVID-19 in recovered adults, tracked with saliva and blood samples**

Goal: Understand how COVID-19 affects the immune system and health over time in adults who have recovered.

Adults aged 18 and over who had a positive COVID-19 test and have recovered from the acute illness are invited to take part. Participants have an interview, a saliva sample and a blood draw at a baseline visit of about 90 minutes, then shorter visits of 20 to 40 minutes monthly for 3 months and every 3 months for up to 2 years. Researchers want to learn how immune responses and health change over time after infection, and how these differ between people, including by age, sex and race.

### NCT06883513
Procedure · auto_passed

**Osteopathic manipulative therapy (hands-on treatment) for long COVID symptoms**

Goal: Investigate whether a hands-on osteopathic sequence improves long COVID symptoms, and whether two sessions help more than one.

Participants are assigned by chance to one of two osteopathic (hands-on, body-based) treatment sequences: one designed for long COVID, and a comparison sequence that targets other areas of the body. At a second in-person visit, everyone receives the long COVID sequence, and participants complete online symptom surveys over about eight weeks, while blood pressure and heart rate are also measured at visits. A small earlier study suggested this sequence may improve smell, and this trial looks at a wider range of symptoms.

### NCT07652034
Observational study · auto_passed

**Headache changes over time in adults with migraine treated by artery embolization**

Goal: Understand how headache frequency changes over time in adults with migraine who undergo embolization.

This registry collects information already recorded during routine care for adults with migraine who have had, or are planning, a procedure called middle meningeal artery (MMA) embolization, in which a doctor blocks a small artery using embolic devices. The procedure is chosen by the treating doctor, not by the study, and no study visits, treatments or tests are added. Over 12 months, researchers will look at patient-reported headache days, headache severity, medication use, disability, quality of life and reported side effects.

### NCT07751497
Medicine · needs_review

**Rimegepant compared with flunarizine to prevent vestibular migraine in adults**

Goal: Determine whether rimegepant works at least as well as flunarizine in reducing days of dizziness and vertigo in adults with vestibular migraine.

Vestibular migraine causes repeated episodes of dizziness or vertigo. Adults are randomly assigned (by chance) to take either rimegepant, a dissolving tablet taken once daily, or flunarizine, taken once nightly, for 12 weeks. Participation lasts about 20 weeks, including a 4-week observation period before treatment and a 4-week safety follow-up. Participants record their symptoms daily in an electronic diary.

Rimegepant blocks a protein called CGRP that is involved in migraine attacks.

Researchers also look at side effects.

Participants know which medicine they receive.

The study takes place in China, Italy, Spain and the United Kingdom.

### NCT07568496
Procedure · needs_review

**Nerve block injection at the back of the head for migraine with medication overuse headache**

Goal: Determine whether a nerve block injection helps people with migraine and medication overuse headache while they stop overused painkillers.

Medication overuse headache is a headache linked to taking pain medicines too often. Adults are assigned by chance to an injection at the back of the head of numbing medicine plus a steroid, or to a salt-water (saline) placebo injection. Participants are followed for 3 months, with headache days, severity and medicine use recorded.A placebo injection has no active medicine.Researchers want to learn whether the nerve block helps during the withdrawal from acute pain medicines.Researchers want to learn whether the nerve block helps people stop overusing pain medicines.Participants are followed for 3 months with headache days, severity and medicine use recorded.

### NCT07280780
Observational study · auto_passed

**Blood sugar changes after a spinal steroid injection in people with and without type 2 diabetes**

Goal: Understand how blood sugar levels change after an epidural steroid injection, and compare people with type 2 diabetes with people without diabetes.

Participants wear a small glucose sensor on the upper arm for about 15 days. On Day 3 they have their already scheduled epidural steroid injection (a steroid medicine, dexamethasone, injected near the spinal nerves in the neck or lower back). Researchers will compare average glucose levels and time spent in the target range before and after the injection. There are three clinic visits, on Days 1, 3 and 15.

### NCT07595549
Medicine · escalated_passed

**Berobenatide, a monthly injection, for weight loss in adults who are overweight or have obesity**

Goal: Determine whether monthly berobenatide injections help adults who are overweight or have obesity lose weight, and whether the medicine is safe.

Participants are assigned by chance (randomized) to receive berobenatide or a placebo (an injection with no medicine in it that looks the same). It is given monthly as a shot under the skin of the belly area. People in the study may also have type 2 diabetes. The study lasts about 20 months, with about 15 visits at the study site and 2 phone visits. Researchers hope it may help people lose weight.

### NCT06576583
Surgery - Cell therapy · needs_review

**Engineered cartilage from nasal cells, implanted during knee surgery, for osteoarthritis behind the kneecap**

Goal: Evaluate whether cartilage grown from a person's own nasal cells improves knee symptoms in patellofemoral osteoarthritis compared with standard surgery.

Cartilage is grown in a laboratory from cells taken from the participant's own nose, then implanted in the knee during an operation. Participants are assigned by chance to this graft or to a standard surgery: a cartilage repair procedure for earlier-stage disease, or a knee-cap joint replacement for later-stage disease. Knee symptoms are tracked with questionnaires for 2 years, and X-rays and MRI scans are also used to look at changes in the joint.

The study is for adults aged 18 to 70.

### NCT06683092
Observational study · needs_review

**Monitoring mental health and liver safety when restarting triple therapy for cystic fibrosis**

Goal: Understand how often mental health, thinking or liver problems return when people with cystic fibrosis start a new triple-therapy medicine after problems with an earlier one.

This study follows people with cystic fibrosis aged 6 and up who had mental health, memory or liver problems with an earlier medicine (elexacaftor/tezacaftor/ivacaftor) and now plan to start vanzacaftor/tezacaftor/deutivacaftor. The study gives no treatment; participants take the medicine as prescribed by their care team. Depending on their group, participants complete daily diaries and surveys for up to a year, and may have a thinking (cognitive) assessment or a liver blood test before starting and about 28 days later. Researchers want to learn how often these problems occur and whether the dose is stopped or changed. Children under 12 have a caregiver complete the diaries and surveys.

### NCT04763993
Surgery · needs_review

**Gastric bypass versus sleeve gastrectomy for acid reflux in people who have obesity**

Goal: Compare whether acid reflux changes differently after sleeve gastrectomy or gastric bypass in people who have obesity and already have reflux.

Adults who have obesity and acid reflux (gastroesophageal reflux disease, or GERD) are assigned by chance to one of two weight-loss operations. Reflux is measured with 24-hour acid monitoring before surgery and again 12 and 24 months afterwards.

Visits also check symptoms, quality of life and other obesity-related conditions.

Researchers hope to learn which operation affects reflux differently.

### NCT07666412
Procedure · needs_review

**Two surgical methods for ovarian endometrioma and their effect on egg supply**

Goal: Compare whether removing an ovarian endometrioma cyst or treating it with argon plasma better preserves ovarian reserve in women having surgery.

Women aged 18 to 40 having surgery for ovarian endometrioma (a cyst on the ovary caused by endometriosis) are assigned by chance to one of two methods: removing the cyst wall, or opening the cyst and treating its inner surface with an argon plasma jet. Ovarian reserve, the supply of eggs left in the ovary, is checked by ultrasound and blood tests over 12 months, and recurrence is also followed.

Researchers hope to learn whether argon plasma affects ovarian reserve differently from cyst removal.

 ::: ignore

### NCT06983769
Device · needs_review

**Mouth appliance versus CPAP machine for sleep apnea and mild memory and thinking problems**

Goal: Compare whether a custom-fitted mouth appliance works as well as a CPAP machine for improving thinking skills in people with sleep apnea.

Adults aged 45 and older with moderate-to-severe obstructive sleep apnea (breathing repeatedly becomes blocked during sleep) and mild cognitive impairment are randomly assigned (by chance) to use either a CPAP machine, which blows air through a mask, or a mouth appliance that holds the lower jaw forward during sleep. Thinking skills are tested at the start, at 6 months and at 12 months, and brain MRI scans are also used to look at brain structure and function.

Researchers hope the mouth appliance will prove to work as well as CPAP for thinking skills.

### NCT06145841
Diagnostic research - Blood test · auto_passed (retry)

**Blood sequencing test for infections in people with advanced HIV and severe pneumonia or sepsis**

Goal: Evaluate how well a blood sequencing test identifies infections in people with HIV and severe pneumonia or sepsis.

Participants have HIV at an advanced stage (AIDS, acquired immunodeficiency syndrome) and severe pneumonia or sepsis. One group has a blood sample tested with metagenomic next-generation sequencing (a method that reads genetic material from the microbes in a sample) alongside usual tests, while the other group has usual tests alone, and groups are based on whether the test was used in routine care. Researchers will compare the germs found by each approach, how often results match the final diagnosis, and follow participants for four weeks.

### NCT04513626
Medicine - Antiviral · auto_passed

**Two-drug HIV treatment (doravirine and raltegravir) for people with suppressed virus**

Goal: Investigate whether switching to doravirine plus raltegravir keeps HIV viral load suppressed in adults already on treatment.

Adults with HIV whose virus is already controlled on their current medicines are assigned by chance (randomized) either to switch straight away to doravirine and raltegravir, two HIV medicines taken together, or to keep their current treatment for 48 weeks and then switch. Viral load, the amount of HIV in the blood, is measured at week 48, and participants are followed for 96 weeks in total. Researchers are looking for treatment options that may reduce long-term side effects and interactions with other medicines.

### NCT06987318
Medicine - Immunotherapy · escalated_category_changed

**Two antibody infusions for people with HIV during a planned pause in HIV medicines**

Goal: Evaluate whether two antibody medicines given together are safe and can help control HIV during a planned pause in HIV treatment.

Adults living with HIV who started HIV medicines (antiretroviral therapy, or ART) early receive two antibody medicines by infusion into a vein, then pause ART under close monitoring. Both groups get the same infusions on different schedules, and restart ART when set criteria are met. Taking part lasts up to 98 weeks.

### NCT07691411
Lifestyle · needs_review

**Smartphone app with personalized self-care messages for people recovering from a stroke**

Goal: Evaluate whether a smartphone self-management program using symptom tracking and machine learning is practical for people recovering from a stroke.

For one week, participants answer brief daily surveys on their phone about mood, thoughts and activities. In the next phase, an app called RehabCare Companion sends personalized self-care messages based on their answers, which a computer program (machine learning) has analyzed. Participants complete assessments of depression, thinking and daily functioning before and after the program, and they take part in a group interview to share their experiences.

The study is looking at how practical and acceptable the program is, and also gives an early look at whether it helps mood, thinking and daily activities.  ||| ONLY_ONE_PARAGRAPH

### NCT07316049
Procedure · escalated_category_changed

**AI decision support tool for doctors treating sudden ischemic stroke**

Goal: Evaluate whether an AI decision support tool for doctors improves recovery in people having an ischemic stroke who are assessed for blood-flow treatment.

Twenty stroke centers are assigned by chance to use the computer tool or to give standard care. The tool reviews a patient's clinical and scan information and shows guideline-based recommendations on clot-dissolving medicine and/or clot removal, but doctors make all final treatment decisions. Adults who arrive within 24 hours of stroke symptoms and are being assessed for these treatments take part, and their recovery is checked 90 days after the stroke.

### NCT07412119
Observational study · auto_passed

**Questionnaires on asthma control and mental health for teenagers with asthma**

Goal: Understand the asthma control, mental health and transition readiness of teenagers aged 12 to 18 with asthma.

Teenagers aged 12 to 18 with asthma, and their parents, will fill in questionnaires about asthma control, anxiety and depression symptoms, self-management, and readiness for the move to adult life. The study lasts 12 months and gives no treatment, and researchers do not change any diagnosis or treatment decisions.

### NCT07558954
Therapy · auto_passed

**Family-supported lung rehabilitation at home for school-age children with asthma**

Goal: Investigate whether a family-based lung rehabilitation program improves asthma control in school-age children versus routine care.

Children aged 6 to 12 with asthma and their families are assigned by chance to either the family-empowered program or the usual rehabilitation care. The family-empowered program includes education, skills training and home-based guidance over 12 weeks. Asthma control is measured using the Childhood Asthma Control Test, a score from 0 to 27 where higher scores mean better control, with follow-up visits continuing 24 and 48 weeks after the program.

### NCT05507840
Procedure · auto_passed

**Light treatment (photobiomodulation) for dry macular degeneration in one eye**

Goal: Investigate whether light treatment reduces late macular degeneration risk in an eye with dry macular degeneration.

This trial compares light treatment (photobiomodulation), given with a Valeda machine, against a very low-intensity light from the same machine. Each participant, aged 50 or older, has dry age-related macular degeneration (AMD) in one eye and wet AMD in the other. The treatment is applied to the dry-AMD eye every six months for two years, and the other eye receives the low-intensity light as the comparison. Researchers will check over three years whether late AMD develops in the dry-AMD eye.

### NCT07786116
Observational study · escalated_passed

**Gut methane levels in Parkinson's disease and related sleep and memory conditions**

Goal: Understand how gut methane levels relate to the progression of Parkinson's disease and related sleep, memory and thinking conditions.

Adults aged 55 and over attend two visits 18 months apart for breath methane tests, stool and blood tests, and checks of thinking and movement. A smaller part of the study gives 15 people with Parkinson's who have high methane levels a daily probiotic capsule (Lactobacillus reuteri) for 18 months to see if it changes methane levels.

### NCT07550231
Medicine · auto_passed

**Finding the best dose of AD-211 tablets for knee osteoarthritis**

Goal: Determine the most suitable dose of the tablet AD-211 for adults who have osteoarthritis of the knee.

Participants are assigned by chance to take one of three doses of AD-211 or a comparison tablet called AD-2113, by mouth twice daily. Treatment lasts about 13 weeks, and researchers track changes in knee pain during activity. Neither participants nor researchers know who receives which tablet.

### NCT07936799
Diagnostic research - Blood test · escalated_passed

**Blood test to guide care for pregnant people with chronic high blood pressure**

Goal: Evaluate whether a larger study using a blood test to guide care in pregnant people with chronic high blood pressure is practical.

Pregnant people being checked for preeclampsia (a pregnancy complication linked to high blood pressure) have blood tests. Results are shared with the care team for one group and kept hidden for the other, assigned by chance. Tests are repeated at later visits or weekly if admitted to hospital.

### NCT06941441
Lifestyle - Exercise · audit_pending

**Remotely monitored home exercise for pulmonary arterial hypertension**

Goal: Evaluate whether a larger study of home exercise for people with pulmonary arterial hypertension is practical.

Participants will follow a tailored, progressive home exercise program for 24 weeks, using a wrist-worn fitness tracker and oxygen level monitoring. Participants will also receive sotatercept as prescribed at no cost, as part of the study plan. This feasibility study looks at whether the program can be carried out and measured at home before a larger study is considered.

### NCT06617273
Device · escalated_passed

**Steady, near-normal eye pressure during cataract surgery in people with diabetic retinopathy**

Goal: Investigate whether keeping eye pressure steady and close to normal during cataract surgery reduces surgical trauma in people with diabetic retinopathy.

People with diabetes who are already planning cataract surgery on both eyes have each eye operated on using a handpiece that senses and regulates pressure inside the eye. One eye is operated on at a near-normal pressure and the other at a higher pressure, and which eye gets which is assigned by chance. Eye measurements are taken before surgery and for up to a month afterwards.

### NCT06944522
Surgery - Cell therapy · auto_passed

**Cell therapy placed into the brain during surgery for Parkinson's disease**

Goal: Determine whether bemdaneprocel, a cell therapy placed into the brain, improves movement symptoms in adults with Parkinson's disease.

Bemdaneprocel is made of immature nerve cells grown from human embryonic stem cells, and it is placed into the brain during an operation. Participants are assigned by chance to receive the cells or a sham surgery (a pretend operation), and neither they nor the study team will know which for the main part of the study. Both groups take medicines to suppress the immune system, and participants are followed for at least 18 months, or up to five years if they receive the cells.

### NCT05452772
Medicine - Psychedelic · auto_passed

**Psilocybin, a psychedelic compound, to help adults quit smoking**

Goal: Determine whether psilocybin, compared with niacin, helps adults who smoke daily quit smoking, measured at 12 months.

Participants are randomly assigned by chance to receive either psilocybin, a psychedelic compound that acts on serotonin receptors in the brain, or niacin, a vitamin used here as a comparison, in two sessions one week apart. Everyone in the trial also receives cognitive behavior therapy (CBT), a talk-based therapy, and whether participants stay smoke-free is checked over 12 months. The researchers expect that psilocybin will lead to more people staying smoke-free than niacin.

### NCT06093477
Supplement - Melatonin · auto_passed

**Melatonin pill for sleep and recovery in teens having major musculoskeletal surgery**

Goal: Evaluate whether a larger study of melatonin for teens having major musculoskeletal surgery is practical and acceptable.

Teens are randomly assigned (by chance) to take either a melatonin pill or a placebo (dummy pill) each day, before and after surgery. Everyone also receives sleep hygiene instructions (habits that support good sleep). Participants wear a watch-like device that records movement, and complete short daily check-in surveys for about 5 weeks around surgery, plus three longer online surveys over 4 months. A parent or caregiver also takes part by completing surveys.

### NCT06682429
Therapy - Physical therapy · needs_review

**Home-based telerehabilitation to improve arm movement after stroke**

Goal: Evaluate whether adding telerehabilitation for arm movement to usual care improves arm function and reduces disability after stroke.

Adults with arm weakness from a stroke 3 to 9 months ago are randomly assigned to usual care with or without telerehabilitation. Telerehabilitation is 70 minutes a day, 6 days a week for 6 weeks, using games, exercises and stroke education on a home computer. Half the sessions are supervised by a therapist. People in the usual care group are offered it after the study.

The study lasts about 8 months and includes 4 in-person visits.

### NCT05573490
Lifestyle - Exercise · auto_passed

**Tai Chi, Qi Gong and brain training for people with early-onset Alzheimer's disease**

Goal: Evaluate whether a program combining Tai Chi, Qi Gong and app-based brain training is practical and may help people with early-onset Alzheimer's disease.

Over 14 weeks, people are assigned by chance (randomized) to either Tai Chi and Qi Gong with a brain training app, or to brain games on the same app with stretching exercises. Participants do the training at home, and memory, thinking, daily functioning and mood are checked after the program and again about 6 months later. Researchers hope the combined program will lead to better results than the comparison group.

### NCT07188623
Therapy - Virtual reality · auto_passed

**Using virtual reality to support behavioral activation for older adults with depression**

Goal: Evaluate whether virtual reality headsets can deliver behavioral activation practically and acceptably for older adults with depression.

Behavioral activation is a therapy that helps people plan and take part in enjoyable or meaningful activities. Every participant meets a clinician once a week for four weeks, and between sessions chooses at least one enjoyable activity a day to do in a loaned virtual reality headset, which looks similar to glasses. Depression scores are measured at each session, and participants complete short questionnaires about their experience with the headset.

### NCT03694626
Diagnostic research · auto_passed

**Developing a test for light sensitivity in people with migraine or brain injury**

Goal: Determine whether measuring facial, pupil and eye electrical responses to light can objectively identify light sensitivity in people with migraine or brain injury.

Participants take part in one visit with several non-invasive eye and face tests while looking at lights of different brightness. These include a hand-held device that records pupil and retina responses, video of the face, small skin electrodes near the eye, eye scans, and wrist sensors that record heart rate and skin conductance. Participants also rate how bright and uncomfortable each light feels. The study includes healthy volunteers and people with migraine or traumatic brain injury, with and without light sensitivity.

### NCT00001372
Observational study · auto_passed

**Studying how systemic lupus erythematosus develops over time in patients and relatives**

Goal: Understand how systemic lupus erythematosus develops and changes over time, and what genetic factors play a role.

Adults and children aged 3 and older with lupus, along with some of their relatives, may take part; no study treatment is given. Patients have a medical history, physical examination, and blood and urine tests, and may also have questionnaires, imaging scans, skin or organ biopsies, and genetic testing, with follow-up at least once a year. Relatives complete a short medical history questionnaire and provide a DNA sample from blood or a cheek swab, and some healthy volunteers also provide blood, urine, and cardiovascular testing.

### NCT06784323
Lifestyle - Nutrition · escalated_passed

**Anti-inflammatory diet using familiar American foods for people with ulcerative colitis**

Goal: Determine whether an anti-inflammatory diet using familiar American foods can help people with ulcerative colitis reach remission and identify who responds.

For up to 8 weeks, participants follow the diet. Some receive three catered meals a day delivered to their homes weekly, and others have weekly video sessions with a dietitian plus a grocery stipend. Participants are assigned by chance, and their symptoms and a stool test are checked.

### NCT06423118
Observational study · escalated_passed

**Sleep apnea and memory and thinking in healthy older adults, measured with wearable sensors**

Goal: Investigate whether sleep measures, including breathing interruptions during sleep, are linked to memory and thinking performance in older adults.

Adults aged 55 to 85 without dementia take a 1-hour set of memory and thinking tests, unless they already did the same tests at the research institute in the past year. They then wear two small sensors, one on the chest and one on a finger, at home for 24 hours. Researchers will look at whether the sleep information from the sensors relates to test performance. No treatment is given, and the record does not describe any direct benefit to participants.

### NCT07472712
Lifestyle - Nutrition · escalated_passed

**Fresh fruit and vegetable prescriptions within a diabetes prevention program for adults with prediabetes**

Goal: Evaluate whether adding a fruit and vegetable prescription program to a diabetes prevention program is practical for adults with prediabetes.

Everyone in the study joins a 12-month lifestyle program on healthy eating and physical activity. Half are also randomly assigned (by chance) to receive bags of fresh fruits and vegetables, four cooking demonstrations, and referrals to community resources if they report social needs. Researchers will track participation and measure blood sugar, weight and physical activity.

### NCT05018793
Medicine - Stem cell therapy · auto_passed

**Donor umbilical cord or placenta stem cells injected into spinal fluid for spinal cord injury**

Goal: Determine whether donor stem cells injected into the spinal fluid are safe for people with spinal cord injury.

Participants will receive one injection of 100 million stem cells, grown in a laboratory from donor umbilical cord or placenta tissue, into the spinal fluid that surrounds the spinal cord. Side effects and complications will be monitored over four years, with assessments before treatment and at 1, 6, 12, 24, 36 and 48 months afterward. The trial also measures changes in movement and sensation using the American Spinal Injury Association (ASIA) scale, but its main focus is safety.

### NCT07226726
Medicine · needs_review

**Nasal stem cell exosome treatment for adults with congenital myasthenic syndrome**

Goal: Evaluate in an early-stage study a nasal treatment made from stem cell exosomes in adults with congenital myasthenic syndrome.

This is an early-stage study in which everyone receives the same treatment: a nasal (through the nose) solution of exosomes, tiny particles released by stem cells taken from umbilical cord or placenta. Participants are checked before treatment and followed for 6 months afterward, with blood oxygen level (oxygen saturation) as the main measurement. Participants must be adults with a doctor's diagnosis and be able to travel to the treatment site.

### NCT05985785
Medicine - Cell therapy · escalated_passed

**Injection of your own bone marrow cells versus steroid injection for knee osteoarthritis**

Goal: Compare whether an injection of a person's own concentrated bone marrow cells reduces knee osteoarthritis pain more than a corticosteroid injection.

Bone marrow is taken from the participant with a needle, concentrated, and injected back into the knee. The other group gets a corticosteroid injection and a sham (pretend) incision. Pain and knee function are tracked with questionnaires for up to 6 months, and people with ongoing pain after steroids may switch to the bone marrow injection.

### NCT04904588
No card (cancer).

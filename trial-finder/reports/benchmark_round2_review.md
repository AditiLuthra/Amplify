# Round 2: cheap tier (Haiku) vs strong tier (Sonnet), fresh trials

80 fresh trials were written by both models with the new rules. This report shows 48: 32 that must be reviewed (routed to Sonnet, Haiku hard flag, or the models disagree on category), 10 of 13 whose only problem is an AI-check issue, and 6 of 35 fully clean. All 80 are in the results file.

For each: fill in the verdict line. Notes on where the models disagree are the most useful.

## NCT07909200

**Registry title:** Temporal Interference Transcranial Alternating Current Stimulation Targeting the BNST or Amygdala for Generalized Anxiety Disorder  
**Why this is in your review:** Haiku hard flag  
**Routing:** cheap (score 3): default cheap tier (score 3 < 4); 3 study arms; 3 interventions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Procedure |
| short_title | Non-invasive brain stimulation targeting deep brain regions for generalized anxiety disorder | Non-invasive deep brain stimulation for adults with generalized anxiety disorder |
| goal | Investigate whether temporal interference stimulation of deep brain regions, the BNST or amygdala, can reduce anxiety in adults with generalized anxiety disorder. | Determine whether painless electrical stimulation through the scalp, aimed at deep brain areas involved in fear, can reduce anxiety in adults with generalized anxiety disorder. |
| description | Current anxiety treatments do not work for everyone, and researchers are looking for new options. This trial explores whether a non-invasive electrical stimulation method, delivered through the scalp, can reach deep brain areas linked to anxiety and reduce symptoms; researchers hope it could offer a new option for people with this condition. | Generalized anxiety disorder involves ongoing, hard-to-control worry. Researchers hope that gently stimulating deep brain areas linked to anxiety, without surgery or implanted devices, could ease symptoms. |
| Automatic flags (* = would escalate) | claims_about_existing_treatments* (Current anxiety treatments do not) | none |
| AI check | misleading_category: "category_label": "Procedure", unsupported_claim: "Current anxiety treatments do not work for everyone, and researchers are looking for new  | misleading_category: "category_label": "Procedure", unsupported_claim: Determine whether painless electrical stimulation through the scalp |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07121712

**Registry title:** Navigated cTBS for the Treatment of Generalized Anxiety Disorder  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure - Continuous theta burst stimulation (cTBS) | Procedure |
| short_title | Non-invasive brain stimulation (cTBS) to treat generalized anxiety disorder | MRI-guided magnetic brain stimulation for adults with generalized anxiety disorder |
| goal | Investigate whether non-invasive brain stimulation can reduce anxiety in adults with generalized anxiety disorder. | Investigate whether magnetic brain stimulation, guided by each person's own brain scan, can reduce anxiety in adults with generalized anxiety disorder. |
| description | Generalized anxiety disorder is the condition this trial targets, and its symptoms are measured with clinical questionnaires. The stimulation uses magnetic pulses aimed at a brain area involved in processing information that may play a role in anxiety. Researchers hope this approach could ease anxiety symptoms and show how it changes brain activity. | Generalized anxiety disorder causes ongoing, excessive worry that can disrupt daily life. Researchers hope that gently stimulating a specific brain area from outside the head, without surgery, could ease anxiety symptoms and help show how the brain is involved. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | eligibility_implication_wrong: short_title: "MRI-guided magnetic brain stimulation for adults with generalized anxiety di |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06563310

**Registry title:** Neurofeedback Enhanced Cognitive Reappraisal Training - Phase 4  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 1): default cheap tier (score 1 < 4); 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Therapy |
| short_title | Real-time brain scan feedback to study emotion control in young adults with anxiety | Brain activity feedback during a brain scan to help young adults with anxiety manage emotions |
| goal | Understand how real-time feedback on one's own brain activity relates to emotion control in young adults with anxiety. | Determine whether seeing their own brain activity during a scan helps young adults with anxiety manage difficult emotions. |
| description | Little is known about how seeing feedback on one's own brain activity during a brain scan relates to the ability to manage emotions in young adults with anxiety. Researchers hope this could reveal which brain areas are involved in emotion control and lay groundwork for testing whether neurofeedback can enhance psychotherapy. | Many young adults with anxiety find it hard to regulate strong emotions, and little is known about the brain areas involved. Researchers hope this work could improve understanding of how the brain handles emotions and lay the groundwork for enhancing talk therapy in the future. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | misleading_category: "category_label": "Therapy", objective_misrepresented: "goal": "Determine whether seeing their own brain activity during a scan helps young adult, unsupported_claim: "Many young adults with anxiety find it hard to regulate strong emotions, and little is kn |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07015996

**Registry title:** Efficacy of Tezepelumab in Peanut Oral Immunotherapy  
**Why this is in your review:** routed to Sonnet, models disagree on category  
**Routing:** strong (score 5): 3 interventions; complex mechanism: immunotherap; population spans children and adults

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine - Immunotherapy |
| short_title | Tezepelumab injections added to peanut immunotherapy for people with peanut allergy | Tezepelumab injections added to peanut oral immunotherapy for people with peanut allergy |
| goal | Determine whether adding tezepelumab injections to peanut immunotherapy helps people with peanut allergy stay tolerant to peanut. | Determine whether adding tezepelumab injections to peanut oral immunotherapy helps people with peanut allergy tolerate peanuts, even after stopping treatment. |
| description | People with peanut allergy can react to very small amounts of peanut, and peanut immunotherapy works by giving gradually increasing doses of peanut to build tolerance. Researchers hope that adding the injected medicine tezepelumab could help people keep tolerating peanut after the treatment period ends. | People with peanut allergy can react to even small amounts of peanut, and oral immunotherapy means eating gradually increasing amounts of peanut protein to build tolerance. Researchers hope that adding an injected medicine that blocks an allergy-related signal in the body could help more people reach lasting tolerance.} |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | unsupported_claim: an injected medicine that blocks an allergy-related signal in the body |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06256146

**Registry title:** Investigating Modified Protocols of Oral Immunotherapy to Validate Efficacy and Safety  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 4): 3 study arms; complex mechanism: immunotherap; population spans children and adults

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Immunotherapy | Medicine - Immunotherapy |
| short_title | Modified oral immunotherapy doses to treat peanut, egg and milk allergies | Modified oral immunotherapy protocols for peanut, milk and egg allergy |
| goal | Determine whether lower-dose or cooked-food oral immunotherapy causes fewer allergic reactions in people with peanut, egg or milk allergy. | Determine whether lower-dose or cooked-food versions of oral immunotherapy can ease peanut, milk or egg allergy with fewer allergic reactions. |
| description | Oral immunotherapy, where people eat gradually larger amounts of a food to build tolerance to it, is now used for food allergies, but many clinicians and patients hesitate because of the risk of allergic reactions during the process. Researchers hope that modified versions, using smaller doses or processed forms of the food, could still build desensitization while causing fewer allergic symptoms. | Oral immunotherapy means eating gradually increasing amounts of the allergy-causing food, but some patients and doctors hesitate because of the risk of allergic reactions during treatment. Researchers hope gentler versions could still build tolerance while causing fewer reactions. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT03936998

**Registry title:** VE416 for Treatment of Food Allergy  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 8): 4 study arms; 4 interventions; complex mechanism: immunotherap; early or combined phase (safety vs effectiveness framing); population spans children and adults; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Experimental oral medicine given with or before peanut immunotherapy for persistent peanut allergy | A mix of gut bacteria combined with low-dose peanut therapy for persistent peanut allergy |
| goal | Determine whether an experimental oral medicine, taken with low-dose peanut immunotherapy, can help people with persistent peanut allergy. | Investigate whether a mix of gut bacteria, taken with small doses of peanut, can help people with persistent peanut allergy. |
| description | Low-dose peanut oral immunotherapy is a treatment that uses small amounts of peanut to help people with peanut allergy, but some people still have persistent allergy. Researchers hope that adding the experimental medicine before or alongside this treatment could help it work better for these patients. | People with peanut allergy have to avoid peanuts and risk reactions if they are exposed. Researchers hope that giving a mix of healthy gut bacteria, after a short course of an antibiotic, could make small daily doses of peanut work better. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | unsupported_claim: "Researchers hope that giving a mix of healthy gut bacteria, after a short course of an an |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07913074

**Registry title:** A Phase 2a Study Comparing the Efficacy, Safety and Tolerability of Pregabalin Eye Drops Comparing With Timolol Eye Drops in Adults With Glaucoma or High Eye Pressure.  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 4): 4 study arms; 4 interventions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Pregabalin eye drops compared with timolol for glaucoma or high eye pressure | Pregabalin eye drops compared with timolol eye drops for glaucoma or high eye pressure |
| goal | Determine whether a new pregabalin eye drop can lower eye pressure as well as timolol in adults with glaucoma or high eye pressure. | Determine whether pregabalin eye drops lower eye pressure as well as timolol eye drops in adults with glaucoma or high eye pressure. |
| description | Timolol is a commonly used eye drop for glaucoma and high eye pressure, and people with these conditions may need additional treatment options. Researchers hope this new pregabalin eye drop could lower eye pressure while remaining safe and well tolerated. | Glaucoma and high eye pressure are managed by lowering the pressure inside the eye, often with daily eye drops such as timolol. Researchers hope this new eye drop, which contains a medicine already known as pregabalin, could lower eye pressure and be well tolerated. |
| Automatic flags (* = would escalate) | none | none |
| AI check | unsupported_claim: people with these conditions may need additional treatment options | unsupported_claim: Glaucoma and high eye pressure are managed by lowering the pressure inside the eye, often  |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07505394

**Registry title:** Efficacy of a Prediction Model-based Algorithm to PREVENT Drug-induced Impulse Control Disorders in Parkinson's Disease  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 3): default cheap tier (score 3 < 4); 2 interventions of different kinds; ambiguous patient experience: behavioral + operative

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Diagnostic research |
| short_title | Prediction app to guide Parkinson's medication choices and prevent impulse control disorders | App that predicts risk to guide Parkinson's medicine choices and prevent impulse control problems |
| goal | Determine whether an app-based prediction algorithm can help doctors choose Parkinson's medicines that prevent harmful impulse control behaviors. | Determine whether an app that predicts individual risk can help doctors adjust Parkinson's medicines to prevent impulse control problems. |
| description | Impulse control disorders, such as compulsive gambling or shopping, affect many people with Parkinson's disease and can have serious personal, social and legal effects. Dopamine-based medicines are a main risk factor, yet doctors currently cannot predict which patients are at risk. Researchers hope a machine learning app that recommends treatment adjustments based on each patient's predicted risk could reduce these behaviors while still controlling movement symptoms. | Some people with Parkinson's disease develop impulse control problems, such as gambling, compulsive shopping or eating, linked to the dopamine medicines that also control movement symptoms. Researchers hope a risk-prediction app could help neurologists adjust treatment for each person, with the doctor still making the final decision. |
| Automatic flags (* = would escalate) | none | none |
| AI check | misleading_category: "category_label": "Procedure" | misleading_category: "category_label": "Diagnostic research" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06481540

**Registry title:** SpiroGym App-Aided Cough Rehabilitation  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Therapy |
| short_title | Phone app guiding breathing muscle training to strengthen cough in Parkinson's disease | Phone app with breathing muscle training to strengthen cough in Parkinson's disease |
| goal | Determine whether adding the SpiroGym app's visual feedback to home breathing muscle training improves cough strength in people with Parkinson's disease. | Determine whether adding a phone app with visual feedback to home breathing muscle training improves cough strength in people with Parkinson's disease. |
| description | People with Parkinson's disease can lose cough strength, which makes it harder to clear the airways. Researchers hope that adding visual feedback from a phone app to home breathing muscle training could help strengthen the cough more than training without feedback. | Parkinson's disease can weaken the muscles used to cough forcefully. Researchers hope an app that shows people how hard they are blowing during home breathing exercises could help them train harder and build a stronger cough.</br> |
| Automatic flags (* = would escalate) | none | none |
| AI check | unsupported_claim: People with Parkinson's disease can lose cough strength, which makes it harder to clear th | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT05507840

**Registry title:** Photobiomodulation for Dry Age Related Macula Degeneration  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Procedure - Photobiomodulation |
| short_title | Light-based photobiomodulation treatment to lower the risk of late macular degeneration in dry AMD eyes | Light treatment to lower the risk of advanced dry macular degeneration in people with wet AMD in the other eye |
| goal | Determine whether photobiomodulation, a light-based treatment, can reduce the risk of late age-related macular degeneration in people with macular degeneration. | Investigate whether light therapy applied to the eye can lower the risk of advanced macular degeneration in people with wet macular degeneration in the other eye. |
| description | People with age-related macular degeneration in one eye face a risk of developing the late form of the disease in the other eye. Researchers hope that a light-based treatment delivered by a device, given every six months, could lower this risk. | Age-related macular degeneration damages the central part of the retina and can affect sight. Researchers hope that repeated sessions of gentle light treatment aimed at the eye could lower the chance that the disease progresses to its late stage.} |
| Automatic flags (* = would escalate) | none | short_title_length* (20 words) |
| AI check | none | misleading_category: category_label: "Procedure - Photobiomodulation" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07715266

**Registry title:** POST CATARACT SURGERY DRY EYE DISEASE  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Preservative-free eye drops to treat dry eye after cataract surgery | New lubricating eye drops for dry eye after cataract surgery |
| goal | Evaluate whether a new preservative-free eye drop is safe and eases dry eye in people with mild to moderate dry eye around cataract surgery. | Evaluate whether a new lubricating eye drop is safe and can ease dry eye symptoms in people having cataract surgery. |
| description | Dry eye is a common problem after cataract surgery, with irritation, burning and dryness that can start in the first week and last for months. Researchers hope this preservative-free lubricating eye drop, which coats and protects the surface of the eye, will be well tolerated and help ease these symptoms. | Many people have irritation, dryness and burning in the eye after cataract surgery, and these symptoms can last for months. Researchers hope this preservative-free eye drop, which coats and protects the eye surface, could help ease dry eye symptoms around the time of surgery. |
| Automatic flags (* = would escalate) | none | none |
| AI check | misleading_category: "category_label": "Medicine", objective_misrepresented: "goal": "Evaluate whether a new preservative-free eye drop is safe and eases dry eye in pe | misleading_category: "category_label": "Medicine" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07917052

**Registry title:** King's Theory-Based Multicomponent Interventions in Heart Failure Patient Rehabilitation  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 1): default cheap tier (score 1 < 4); 4 primary outcomes

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Lifestyle | Therapy |
| short_title | Spousal support, education and telemonitoring to improve self-care in heart failure rehabilitation | Spouse support, education and remote monitoring to help people with heart failure during cardiac rehabilitation |
| goal | Investigate whether a spouse-supported education and monitoring program improves self-care and activity in heart failure rehabilitation. | Investigate whether a program combining spouse support, education and remote check-ins can improve self-care and physical activity in people with heart failure. |
| description | Heart failure is a long-term condition linked to hospital readmissions, and keeping up self-care habits at home after cardiac rehabilitation is a major challenge. Researchers hope a care model that involves the patient's spouse, teaches self-care and tracks progress could help patients sustain healthy self-care and physical activity. | People with heart failure in cardiac rehabilitation can find it hard to keep up self-care habits once they are at home. Researchers hope a nurse-guided program involving the patient's spouse, goal setting and regular remote check-ins could help people keep up self-care and stay more active. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06664073

**Registry title:** Heart Risk 6 Scale in Emergency Department Acute Heart Failure Patients  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Heart risk score for predicting serious outcomes in emergency acute heart failure patients | Heart risk scale to predict serious short-term outcomes in emergency patients with acute heart failure |
| goal | Determine whether the HEARTRISK6 score can predict short-term serious outcomes in Egyptian emergency patients with acute heart failure. | Determine whether a risk scale called HEARTRISK6 can predict serious short-term health problems in people with acute heart failure seen in emergency departments. |
| description | Doctors treating people with acute heart failure in emergency departments need reliable ways to predict which patients may face serious outcomes in the short term. This study will measure how well the HEARTRISK6 scale, a scoring tool, predicts these outcomes in patients in Egypt. | This study follows people with sudden worsening heart failure who come to the emergency department and measures how well the scale matches what happens to them over a short time. Researchers want to learn how well this scale can predict serious outcomes in an Egyptian population. |
| Automatic flags (* = would escalate) | effect_without_hope_framing | none |
| AI check | unsupported_claim: Doctors treating people with acute heart failure in emergency departments need reliable wa | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06772194

**Registry title:** Taiwan Post-Stroke Disability Study  
**Why this is in your review:** Haiku hard flag  
**Routing:** cheap (score 1): default cheap tier (score 1 < 4); 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Tracking disabilities after stroke in acute stroke patients across Taiwan | Tracking long-term disabilities after stroke in people in Taiwan |
| goal | Understand how stroke causes disabilities such as movement, swallowing, memory, depression and epilepsy problems, and how these change over time in people in Taiwan. | Understand how common different disabilities are after a stroke in Taiwan, and what raises the risk of them. |
| description | Past research on stroke recovery has focused mainly on function at three months, yet stroke can cause many other lasting disabilities. Researchers want to learn how common these problems are, what raises the risk of them, and how they change over the first year, with the hope of finding ways to reduce the burden of stroke in Taiwan. | Stroke can cause many kinds of disability, including problems with movement, swallowing, thinking, mood and seizures, but past research has mostly looked at how people are doing three months after a stroke. This study follows people after a stroke, using surveys, assessments, scans and blood samples, to see which disabilities develop and how they change over the following year. |
| Automatic flags (* = would escalate) | observational_description_hopes* | none |
| AI check | objective_misrepresented: Goal: "Understand how stroke causes disabilities such as movement, swallowing, memory, dep | objective_misrepresented: goal: "Understand how common different disabilities are after a stroke in Taiwan, and what |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07363603

**Registry title:** Tianasen (ASO-GNAO1) for GNAO1-Encephalopathy With Epilepsy and Movement Disorders.  
**Why this is in your review:** routed to Sonnet, models disagree on category  
**Routing:** strong (score 6): complex mechanism: antisense; complex design: dose escalation; early or combined phase (safety vs effectiveness framing); 4 primary outcomes

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine - Gene therapy |
| short_title | Antisense drug injected into spinal fluid for children with GNAO1-related epilepsy | Gene-targeting medicine injected into the spinal fluid for children with GNAO1 epilepsy and movement disorders |
| goal | Investigate whether an antisense drug can reduce seizures and abnormal movements in children with GNAO1 disorder. | Evaluate whether a gene-targeting medicine given into the spinal fluid can reduce seizures and abnormal movements in children with GNAO1 disease. |
| description | Children with GNAO1 encephalopathy have a rare, severe condition caused by a change in the GNAO1 gene, and it brings seizures and involuntary movements. Researchers hope this drug, delivered by injection into the fluid around the spinal cord and brain, could slow or reduce these symptoms. | GNAO1 encephalopathy is a rare genetic brain condition that causes seizures and uncontrolled movements in children. Researchers hope this medicine, designed to act on the faulty gene's activity, could ease these symptoms. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | misleading_category: category_label: "Medicine - Gene therapy" (record describes an antisense oligonucleotide,  |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT05664854

**Registry title:** Electrical Impedance Tomography & Selective Stimulation of Vagus Nerve  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Diagnostic research - Imaging |
| short_title | Mapping vagus nerve fibers with electrical imaging and stimulation during epilepsy device surgery | Mapping which parts of the vagus nerve serve which organs during vagus nerve stimulator surgery |
| goal | Understand how different fibers inside the vagus nerve control organs such as the heart and lungs, using electrical imaging and stimulation during surgery. | Develop a way to map which parts of the vagus nerve connect to the heart, lungs and other organs in adults having nerve stimulator surgery. |
| description | Electrical stimulation of the vagus nerve can affect organs beyond the intended target, and the layout of the fibers inside the human neck vagus nerve is largely unknown. People already having a vagal nerve stimulator implanted to treat epilepsy will have electrode cuffs placed around their exposed nerve during that surgery, and researchers hope this could help future nerve stimulation be more precise. | Stimulating the vagus nerve, which links the brain to many organs, can cause unwanted effects because it is not known which parts of the nerve supply which organs. Researchers hope that mapping the nerve during an operation people are already having to implant a vagus nerve stimulator for epilepsy could help make future stimulation more targeted. Temporary electrode cuffs are placed on the nerve for about 30 minutes during that surgery.  |
| Automatic flags (* = would escalate) | none | none |
| AI check | misleading_category: "category_label": "Procedure" (the registry intervention type is DEVICE: nerve cuff electr | misleading_category: "category_label": "Diagnostic research - Imaging" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07228845

**Registry title:** Effectiveness Comparison of 3D-Printed and Conventional Ear Tip Comfort in Individuals With Hearing Loss  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 3): default cheap tier (score 3 < 4); 3 study arms; 3 interventions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Procedure |
| short_title | 3D-printed versus conventional hearing aid ear tips for adults with hearing loss | 3D-printed ear tips versus standard ear tips for hearing aid users with hearing loss in both ears |
| goal | Compare whether 3D-printed ear tips are as comfortable as conventional ones for adults with hearing loss. | Compare 3D-printed ear tips with standard ear tips for comfort and fit in adults with hearing loss in both ears who use hearing aids. |
| description | Access to affordable and timely hearing care is a major challenge for many people, partly because hearing aid fittings can be expensive and take a long time to arrange. This trial fits hearing aids with customized 3D-printed or conventional ear tips and compares them, and researchers hope 3D-printed tips could perform as well as or better in comfort, sound quality and fit, while being quicker and cheaper to make. | Hearing care can be costly and slow to receive, which makes it hard for many people to get well-fitted hearing aids. Researchers hope 3D-printed ear tips could turn out to be as comfortable and good-sounding as standard ones, and they will also look at how long each takes to make and what each costs. |
| Automatic flags (* = would escalate) | none | none |
| AI check | misleading_category: "category_label": "Procedure" | misleading_category: "category_label": "Procedure" (the registry intervention type is DEVICE: hearing aids with |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT05775367

**Registry title:** Cochlear Implants in Young Children With SSD  
**Why this is in your review:** Haiku hard flag, models disagree on category  
**Routing:** cheap (score 2): default cheap tier (score 2 < 4); 3 study arms; 6 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Surgery - Null | Surgery |
| short_title | Cochlear implant placed during surgery for infants and toddlers with single-sided deafness | Cochlear implant surgery for infants and toddlers deaf in one ear |
| goal | Investigate whether cochlear implantation can improve hearing in infants and toddlers with deafness in one ear. | Evaluate whether cochlear implants are safe and help young children who are deaf in one ear hear better. |
| description | Children with deafness in one ear often have difficulty hearing speech in noisy places and judging where sounds come from. Researchers hope that giving young children access to sound through a cochlear implant, a device placed in the ear by surgery, could improve their hearing and auditory development. | Children deaf in one ear can have trouble hearing in noisy places and telling where sounds come from. Researchers hope a cochlear implant, a device placed in the ear during surgery to provide access to sound, could help young children hear and develop speech and language. |
| Automatic flags (* = would escalate) | subcategory_not_on_list* (Null) | none |
| AI check | unsupported_claim: Children with deafness in one ear often have difficulty hearing speech in noisy places and | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06394310

**Registry title:** Dry Needling in Multiple Sclerosis  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure - Dry needling | Procedure - Dry needling |
| short_title | Dry needling to ease muscle stiffness in adults with multiple sclerosis | Dry needling with tiny needles for muscle tightness in people with multiple sclerosis |
| goal | Determine whether dry needling can reduce muscle stiffness and improve balance and walking in people with multiple sclerosis. | Investigate whether dry needling can reduce muscle tightness and improve walking and balance in people with multiple sclerosis. |
| description | People with multiple sclerosis can experience spasticity, meaning muscle tightness, which this trial aims to address. Dry needling uses tiny needles, similar to those used in acupuncture, placed into muscle spots to target stiffness; researchers hope it may also help improve balance and walking. | Multiple sclerosis can cause muscle tightness, called spasticity, which can make moving and balancing harder. Researchers hope dry needling, which uses tiny needles placed in tight muscles such as the calf, could offer a minimally invasive, medication-free way to ease stiffness and improve mobility. |
| Automatic flags (* = would escalate) | none | none |
| AI check | objective_misrepresented: Determine whether dry needling can reduce muscle stiffness and improve balance and walking | objective_misrepresented: Investigate whether dry needling can reduce muscle tightness and improve walking and balan |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07333196

**Registry title:** Tongji NADs Cohort  
**Why this is in your review:** Haiku hard flag  
**Routing:** cheap (score 2): default cheap tier (score 2 < 4); 6 primary outcomes; 9 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Following adults with autoimmune diseases of the nerves, brain, spinal cord and muscles over time | Long-term real-world follow-up of adults with autoimmune diseases of the nerves and muscles |
| goal | Understand how neurological autoimmune disorders progress and respond to treatment over time in a real-world group of patients. | Understand how autoimmune nerve and muscle diseases, such as multiple sclerosis and myasthenia gravis, progress and respond to usual care over time. |
| description | These immune-driven diseases attack the nerves, brain, spinal cord or muscles, and treatment outcomes vary widely between patients. Randomized trials often use narrow patient groups and short follow-up, so they may miss how these diseases unfold in everyday clinical care. Researchers will follow participants and record measures such as disability scores, muscle strength and relapse rates, and hope the results could help guide future treatment decisions. | These immune system diseases attack the brain, nerves or muscles, and patients can differ widely in symptoms, relapses and how they respond to treatment. Researchers will follow adults receiving their usual care, measuring disability, relapses and side effects, to learn more about how these conditions unfold in everyday practice. |
| Automatic flags (* = would escalate) | jargon_in_description (Randomized), observational_description_hopes* | effect_without_hope_framing |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07526493

**Registry title:** Safety and Pharmacodynamics of QH103 Cell Injection in the Treatment of Patients With Relapsed/Refractory Antibody-Mediated Neurological Autoimmune Diseases.  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 6): 3 interventions; complex design: dose escalation; early or combined phase (safety vs effectiveness framing); 7 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Cell therapy | Medicine - Cell therapy |
| short_title | Engineered immune cell injection for relapsed antibody-mediated neurological autoimmune diseases | Donor-derived engineered immune cells for autoimmune nerve and muscle diseases that returned or resisted treatment |
| goal | Evaluate whether an injection of donor-derived, engineered immune cells is safe and well tolerated in people with relapsed antibody-mediated neurological autoimmune diseases. | Evaluate whether engineered immune cells from donors are safe for adults with autoimmune diseases of the nerves and muscles that have returned or not responded to treatment. |
| description | In these conditions, the immune system produces antibodies that attack nerves, muscles or the brain, and the disease can return or not respond to current treatment. Participants receive chemotherapy drugs to prepare the body, then an infusion of immune cells engineered to target CD19, a protein found on certain immune cells involved in the attack. Researchers hope this approach could eventually offer a new option for people whose disease has not responded to existing treatments. | Some autoimmune diseases of the nervous system come back or do not respond to treatment, because the body's own antibodies attack healthy nerves or muscles. Researchers hope engineered immune cells that target the cells making these antibodies could one day offer a new option for these conditions.} |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | unsupported_claim: short_title: "Donor-derived engineered immune cells for autoimmune nerve and muscle diseas |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07786116

**Registry title:** The Role of METhanogens in the PROgression Of Parkinson's Disease and Related Neurological Conditions  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 2): default cheap tier (score 2 < 4); 7 primary outcomes; 22 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Supplement - Probiotic | Observational study |
| short_title | Probiotic capsules to lower gut methane in people with Parkinson's disease | Gut methane and the progression of Parkinson's disease and memory conditions |
| goal | Investigate whether a daily probiotic capsule can lower high gut methane levels in people with Parkinson's disease. | Understand how gut methane, measured by a breath test, relates to gut problems and disease progression in Parkinson's and memory conditions. |
| description | Gut problems such as constipation are common in people with Parkinson's and are thought to be linked to how the disease progresses, but the reason is unclear. Methane, a gas made by microorganisms in the gut, is measured by a simple breath test and is often higher in people with Parkinson's. Researchers hope that lowering methane with a probiotic could help them understand whether gut changes affect the disease. | This study will measure breath methane and follow gut symptoms, blood and stool markers, and clinical symptoms over time in people with Parkinson's, people at higher risk of it, people with memory and thinking problems, and healthy volunteers. A smaller part will look at whether a daily probiotic capsule changes methane levels in some people with Parkinson's. Researchers want to learn how gut changes may be linked to these brain conditions. |
| Automatic flags (* = would escalate) | supplement_category_without_supplement_type | none |
| AI check | unsupported_claim: Gut problems such as constipation are common in people with Parkinson's | misleading_category: "category_label": "Observational study" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT04123314

**Registry title:** Psilocybin for Depression in People With Mild Cognitive Impairment or Early Alzheimer's Disease  
**Why this is in your review:** all checks clean (random sample)  
**Routing:** cheap (score 1): default cheap tier (score 1 < 4); 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Psychedelic | Medicine - Psychedelic |
| short_title | Psilocybin to treat depression in people with mild memory loss or early Alzheimer's disease | Psilocybin (psychedelic mushroom compound) for depression in mild memory loss or early Alzheimer's disease |
| goal | Investigate whether psilocybin can safely ease depression in people with mild cognitive impairment or early Alzheimer's. | Evaluate whether psilocybin, a psychedelic drug, is safe and can ease depression in people with mild memory problems or early Alzheimer's disease. |
| description | Depression can affect people with mild cognitive impairment or early Alzheimer's disease. Researchers hope that psilocybin, a hallucinogenic drug given under supportive conditions, may ease depression and may also improve quality of life for these people. | People with mild memory problems or early Alzheimer's disease can also live with depression, which may affect their quality of life. Researchers hope psilocybin, given in a supportive setting, could help ease depression and improve quality of life in this group. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06090591

**Registry title:** Cardiology Research Dubrava Prospective Registry  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 4): 6 study arms; 5 primary outcomes; 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Long-term follow-up of heart patients treated for heart failure, irregular heartbeat or heart attack | Long-term follow-up of heart patients treated at one hospital's cardiology department |
| goal | Understand how patients treated for heart failure, irregular heartbeat or acute coronary syndrome fare over time. | Understand how patients with heart failure, irregular heartbeat, atrial fibrillation or acute coronary syndrome do over time after their usual heart treatments. |
| description | Patients with these heart conditions receive treatments such as heart failure medicines (SGLT-2 inhibitors), implanted heart rhythm devices like defibrillators and pacemakers, and suction removal of blood clots, and doctors want to learn how they do over the long term. This single-centre registry follows patients treated in one hospital's cardiology department and records outcomes including cardiovascular deaths, freedom from irregular heartbeats, bleeding, and levels of a blood marker of heart strain (NT-proBNP). | This registry follows adults treated at one university hospital's cardiology department, including people with heart attacks, heart failure, atrial fibrillation, and those who receive heart devices or procedures. Researchers will record outcomes such as deaths from heart causes, heart rhythm problems, bleeding, and a blood marker of heart strain, to learn more about how these patients fare. |
| Automatic flags (* = would escalate) | effect_without_hope_framing | effect_without_hope_framing |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06500988

**Registry title:** Mobile Health Technology-Enabled AFib Management  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Lifestyle |
| short_title | Digital program to help adults with atrial fibrillation manage their condition and episodes | A digital program to help adults manage atrial fibrillation and improve quality of life |
| goal | Evaluate whether a digital toolkit can improve quality of life in adults with atrial fibrillation, an irregular heartbeat. | Evaluate whether one digital program for managing atrial fibrillation can improve quality of life and reduce time spent in an irregular heartbeat. |
| description | Atrial fibrillation episodes can cause anxiety and reduce quality of life, and patients need to learn about their treatment options and lifestyle changes. Researchers hope this digital program, which guides patients in learning about atrial fibrillation care, starting and sticking with recommended therapies and lifestyle changes, and managing episodes, could improve how patients feel day to day. | Atrial fibrillation is an irregular heartbeat, and episodes can bring anxiety and lower quality of life. Researchers hope a digital toolkit that teaches patients about their options, supports healthy habits and treatment use, and guides them during episodes could help them feel more in control. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | misleading_category: "category_label": "Lifestyle", objective_misrepresented: "goal": "Evaluate whether one digital program for managing atrial fibrillation can improve |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06631287

**Registry title:** Randomized Double-Blind Placebo-Controlled Trial EValuating Baricitinib on PERSistent NEurologic and Cardiopulmonary Symptoms of Long COVID  
**Why this is in your review:** all checks clean (random sample)  
**Routing:** cheap (score 1): default cheap tier (score 1 < 4); 4 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Baricitinib tablets to improve thinking and breathing symptoms in adults with Long COVID | Baricitinib tablets for lasting brain and breathing symptoms of Long COVID |
| goal | Determine whether baricitinib, a pill that calms the immune system, can improve brain function in people with Long COVID. | Investigate whether baricitinib, an anti-inflammatory pill, can improve thinking and other lasting symptoms in adults with Long COVID. |
| description | Long COVID can cause lasting problems with thinking, memory and breathing that continue long after the initial infection. Researchers hope that baricitinib, an immune-calming pill, might ease these lasting symptoms and improve daily function. | Some people continue to have symptoms such as problems with thinking, tiredness and breathlessness long after a COVID-19 infection. Researchers hope baricitinib, a medicine that calms the immune system, could ease these symptoms. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT04362150

**Registry title:** Long-term Impact of Infection With Novel Coronavirus (COVID-19)  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 1): default cheap tier (score 1 < 4); 4 primary outcomes

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Studying long-term immune responses in adults recovered from COVID-19 | Following people who have recovered from COVID-19 to understand long-term effects on the body |
| goal | Understand why immune responses after COVID-19 infection vary between people over the long term, by studying volunteers who have recovered. | Understand how the immune system responds over time in people who have recovered from COVID-19, and why this differs between individuals. |
| description | Long after recovering from COVID-19, people can differ widely in how their immune systems respond, and the reasons are not well understood. This study collects and stores samples from recovered volunteers along with detailed health information, so researchers can study virus, immune and other host factors over time. | This study follows adults who have recovered from a COVID-19 infection and collects clinical information and samples, such as blood, to build a research sample bank. Researchers want to learn more about the virus, the immune system and personal factors that shape long-term responses to COVID-19. |
| Automatic flags (* = would escalate) | none | none |
| AI check | objective_misrepresented: Goal: "Understand why immune responses after COVID-19 infection vary between people over t | unsupported_claim: collects clinical information and samples, such as blood, to build a research sample bank |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06883513

**Registry title:** Osteopathic Manipulative Therapy Effects on Post-Acute Sequelae of COVID-19 (PASC) or Long COVID  
**Why this is in your review:** all checks clean (random sample)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Therapy |
| short_title | Hands-on osteopathic manual therapy to ease long COVID symptoms in adults | Hands-on osteopathic treatment for people with long COVID symptoms |
| goal | Investigate whether a hands-on osteopathic manual therapy protocol can improve a range of symptoms in people with long COVID. | Investigate whether hands-on osteopathic treatment can improve symptoms in adults with long COVID. |
| description | Some people have symptoms that last long after a COVID-19 infection, including loss of smell. A small earlier study suggested that a specific osteopathic manual therapy protocol may improve smell, and researchers hope this hands-on approach could also help with other long COVID symptoms. | People with long COVID can live with ongoing symptoms after the initial infection has passed. Osteopathic manipulative therapy uses gentle hands-on techniques on the body, and researchers hope this approach could help ease a broader range of long COVID symptoms. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07652034

**Registry title:** EMBRACE-OBS: Single-Site Observational Registry of Patient-Reported Outcomes Following MMA Embolization for Migraine  
**Why this is in your review:** all checks clean (random sample)  
**Routing:** cheap (score 3): default cheap tier (score 3 < 4); conflicting source information: registered observational but lists a drug/device/procedure intervention

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Tracking headache changes in adults with migraine who have middle meningeal artery embolization | Tracking migraine changes in adults after a procedure that blocks a blood vessel near the brain |
| goal | Understand how migraine headaches change over time after middle meningeal artery embolization. | Understand how headache frequency and daily life change over time in adults with migraine who have middle meningeal artery embolization. |
| description | Migraine can bring repeated headaches that affect work, daily activities and quality of life. This registry collects information that patients report during routine care from adults who have had, or are planning, middle meningeal artery embolization, a procedure that blocks a small blood vessel around the brain. Researchers want to learn how headache frequency, severity, medicine use and migraine-related disability change over time. | This study looks at information already recorded during routine care from adults with migraine who have had, or plan to have, a procedure that blocks a small artery covering the brain. Researchers will follow headache frequency and severity, medication use, disability, quality of life and side effects over time, without changing anyone's care. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | eligibility_implication_wrong: This study looks at information already recorded during routine care from adults with migr |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07751497

**Registry title:** A Randomized, Open-Label, Multi-Center Study of Vestibular Migraine Prevention: Rimegepant Versus Flunarizine Non-inferiority Study  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Rimegepant versus flunarizine to prevent vestibular migraine in adults | Rimegepant compared with flunarizine to prevent vestibular migraine attacks in adults |
| goal | Determine whether rimegepant, a migraine-blocking tablet, is not inferior to flunarizine in preventing dizziness and vertigo episodes in adults with vestibular migraine. | Compare rimegepant with flunarizine to see whether rimegepant works as well at preventing dizziness and vertigo days in adults with vestibular migraine. |
| description | Vestibular migraine causes repeated episodes of dizziness or vertigo, often with migraine headaches, and it is one of the most frequent diagnoses in dizziness clinics. Little high-quality evidence exists to guide its preventive treatment. Researchers hope this comparison could help identify a useful preventive option for people living with this condition. | Vestibular migraine causes repeated episodes of dizziness or vertigo, often with migraine headaches, and there is little high-quality evidence to guide preventive treatment. Researchers hope rimegepant, a newer medicine that blocks a protein involved in migraine attacks, could prove to be an option as good as flunarizine, a medicine commonly used for prevention in some countries. |
| Automatic flags (* = would escalate) | none | none |
| AI check | objective_misrepresented: Determine whether rimegepant, a migraine-blocking tablet, is not inferior to flunarizine i | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07568496

**Registry title:** Greater Occipital Nerve Block for Migraine With Medication Overuse Headache  
**Why this is in your review:** Haiku hard flag  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure - Nerve block | Procedure - Nerve block |
| short_title | Greater occipital nerve block to help people with migraine and medication overuse headache | Nerve block injection at the back of the head for migraine with medication overuse headache |
| goal | Investigate whether a nerve block injection of numbing medicine and steroid can reduce medication overuse headache in people with migraine. | Determine whether a nerve block injection at the back of the head can help people with migraine and medication overuse headache. |
| description | Medication overuse headache develops when frequent painkiller use for migraine causes ongoing headaches, and cutting back on these painkillers often brings withdrawal headaches. Researchers hope an injection that blocks a nerve at the back of the head, given as a bridge during this process, could reduce these headaches. | Medication overuse headache, caused by taking too many pain medicines, is hard to treat, and stopping the medicines can bring withdrawal headaches. Researchers hope a numbing and anti-inflammatory injection near a nerve at the back of the head could help people through this stage. |
| Automatic flags (* = would escalate) | claims_condition_is_common* (frequent) | claims_about_existing_treatments* (many pain medicines, is hard) |
| AI check | misleading_category: "category_label": "Procedure - Nerve block", unsupported_patient_benefit: "short_title": "Greater occipital nerve block to help people with migraine and medication  | misleading_category: "category_label": "Procedure - Nerve block" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07280780

**Registry title:** CGM-Based Glycemic Analysis After ESI  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 4): conflicting source information: registered observational but lists a drug/device/procedure intervention; 5 conditions

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Blood sugar changes after epidural steroid injections in people with diabetes | Tracking blood sugar after spinal steroid injections in people with and without type 2 diabetes |
| goal | Understand how blood sugar changes after a spinal steroid injection in people with and without diabetes. | Understand how blood sugar changes after a steroid injection near the spine in people with and without type 2 diabetes. |
| description | Epidural steroid injections are used for back and leg pain from spinal conditions, but their effect on blood sugar is not fully known, especially in people with type 2 diabetes. This study will track blood sugar continuously with a wearable sensor in adults with type 2 diabetes and in adults without diabetes, before and after the injection. | Steroid injections near the spine are used for nerve pain from conditions like spinal stenosis or a herniated disc, and steroids can affect blood sugar. Researchers will use a small arm sensor to follow glucose levels around the injection, to learn whether people with diabetes see higher or longer-lasting rises than people without diabetes. |
| Automatic flags (* = would escalate) | none | none |
| AI check | eligibility_implication_wrong: "short_title": "Blood sugar changes after epidural steroid injections in people with diabe | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07595549

**Registry title:** A Study to Learn About the Study Medicine Called Berobenatide (PF-08653944) in People With Overweight or Obesity  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 2): default cheap tier (score 2 < 4); 5 study arms

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Once-monthly berobenatide injection for adults with overweight or obesity | Monthly injection of a new weight-loss medicine for adults with overweight or obesity |
| goal | Determine whether a once-monthly injected medicine called berobenatide can help adults with overweight or obesity lose weight. | Investigate whether a once-monthly injected medicine can help adults with overweight or obesity lose weight. |
| description | Many adults with overweight or obesity find it hard to lose weight and keep it off. Researchers hope berobenatide, a medicine given as a shot under the skin once a month, could help people lose weight. | Many adults with overweight or obesity look for ways to lose weight. Researchers hope this new medicine, given as a shot under the skin once a month, could help people lose weight. |
| Automatic flags (* = would escalate) | none | none |
| AI check | unsupported_claim: Many adults with overweight or obesity find it hard to lose weight and keep it off. | exaggerated_innovation: "Monthly injection of a new weight-loss medicine for adults with overweight or obesity", exaggerated_innovation: "Researchers hope this new medicine, given as a shot under the skin once a month, could he |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06576583

**Registry title:** Implantation of Engineered Cartilage Grafts for Treatment of Patellofemoral Osteoarthritis Versus Surgical Comparators.  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 8): 4 study arms; 3 interventions; ambiguous patient experience: medicinal + operative; complex mechanism: stem cell

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Surgery - Cell therapy | Surgery - Cell therapy |
| short_title | Engineered nasal cartilage cells implanted during surgery for kneecap osteoarthritis | Lab-grown cartilage from nasal cells implanted during knee surgery for patellofemoral osteoarthritis |
| goal | Compare engineered cartilage grown from nasal cells with standard surgeries for kneecap osteoarthritis in adults. | Determine whether implanting cartilage grown from a patient's own nasal cells can improve knee function and pain in people with osteoarthritis behind the kneecap. |
| description | Treatment for kneecap osteoarthritis depends on how advanced the disease is, ranging from a bone-drilling repair to a kneecap joint replacement. Researchers hope a graft made from a patient's own nasal cartilage cells, implanted during an operation, could offer another way to repair the damaged joint. | Patellofemoral osteoarthritis is wear of the joint between the kneecap and thigh bone, and it can cause knee pain and limit movement. Researchers hope that cartilage grown from a person's own nasal cells and implanted into the knee during surgery could offer a better way to treat the damaged joint than the surgical options used now. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07550231

**Registry title:** Determining the Optimal Dose of AD-211 in Patients With Osteoarthritis of the Knee  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 4): 4 study arms; 7 interventions; thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine |
| short_title | Testing different doses of AD-211 pill for knee osteoarthritis pain | Tablet medicine taken twice daily for knee osteoarthritis pain, testing different doses |
| goal | Determine which dose of the AD-211 tablet best reduces pain during activity in adults with knee osteoarthritis. | Determine which dose of a new tablet medicine works best for adults with knee osteoarthritis. |
| description | Knee osteoarthritis can cause pain when people move or are active, and this trial compares several doses of AD-211, a tablet taken by mouth, to see which one works best for that pain. Researchers hope the results will identify a dose that could be useful for relieving knee pain in future patients. | Knee osteoarthritis can cause pain during everyday activity. Researchers hope this study can help find the dose of this new medicine that best eases knee pain. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | exaggerated_innovation: Determine which dose of a new tablet medicine works best for adults with knee osteoarthrit |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07936799

**Registry title:** DISPATCH: Decreasing Intervention Using sFlt-1/PlGF Applied to Chronic Hypertension  
**Why this is in your review:** all checks clean (random sample)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Diagnostic research - Blood test | Diagnostic research - Blood test |
| short_title | Blood test to guide care for pregnant people with chronic high blood pressure | Blood test to help guide care for pregnant women with chronic high blood pressure |
| goal | Evaluate whether a blood test for preeclampsia can be used to guide care in pregnant people with chronic high blood pressure. | Evaluate whether a blood test for preeclampsia can help doctors manage pregnancies in women with chronic high blood pressure. |
| description | Pregnant people with chronic high blood pressure can develop preeclampsia, a pregnancy complication, and are often checked for it during emergency visits or hospital stays. Researchers hope a blood test measuring two proteins linked to preeclampsia could help clinicians decide on care, and this pilot study checks whether such a test can be used in this way. | Pregnant women with long-term high blood pressure are sometimes evaluated for preeclampsia, a pregnancy complication that raises blood pressure, and it can be hard to tell if it is developing. Researchers hope a blood test measuring two pregnancy-related proteins could help care teams avoid unneeded hospital stays or early deliveries. |
| Automatic flags (* = would escalate) | none | feasibility_trial_described_as_effectiveness |
| AI check | none | phase_confusion: Goal: "Evaluate whether a blood test for preeclampsia can help doctors manage pregnancies  |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06941441

**Registry title:** PAH Exercise Study  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 1): default cheap tier (score 1 < 4); 4 primary outcomes

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy - Physical therapy | Lifestyle - Exercise |
| short_title | Remotely monitored home exercise for people with pulmonary arterial hypertension | At-home exercise program for people with pulmonary arterial hypertension starting sotatercept |
| goal | Evaluate whether a remotely monitored home exercise program is practical for people with pulmonary arterial hypertension. | Evaluate whether a remotely monitored home exercise program is practical for adults with pulmonary arterial hypertension starting a new medicine. |
| description | People with pulmonary arterial hypertension who are already starting sotatercept treatment are the group studied. Researchers hope a tailored home exercise program, tracked with a wrist-worn fitness tracker that also measures blood oxygen levels, could be a practical way to support their physical function. | Pulmonary arterial hypertension is a condition of high blood pressure in the lung arteries, and the record describes exercise during new drug treatment as something still to be explored. Researchers hope a tailored home program, tracked with a wrist-worn fitness tracker and oxygen monitoring, could help people stay active and function better while they start sotatercept. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | exaggerated_innovation: Goal: "...adults with pulmonary arterial hypertension starting a new medicine." Descriptio |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07558954

**Registry title:** Application Construction and Effect Evaluation of Family-empowered Pulmonary Rehabilitation in School-age Children With Asthma  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Therapy |
| short_title | Family-empowered lung rehabilitation at home for school-age children with asthma | Family-led lung rehabilitation program at home for school-age children with asthma |
| goal | Determine whether a family-empowered lung rehabilitation program can improve asthma control in school-age children. | Evaluate whether a family-involved lung rehabilitation program can improve asthma control in school-age children. |
| description | Good day-to-day asthma control is key to how well children with asthma can live their lives, and it depends on how the condition is managed at home. Researchers hope that involving families through education, skills training and home-based guidance could help children gain better control of their asthma. | Children with asthma need ongoing care to keep their symptoms under control, and families play a big part in that care. Researchers hope a program that teaches families and guides rehabilitation at home could help children keep their asthma better controlled. |
| Automatic flags (* = would escalate) | none | none |
| AI check | unsupported_claim: Good day-to-day asthma control is key to how well children with asthma can live their live | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07412119

**Registry title:** Research on Disease Control and Mental Health Status of Adolescent Asthma Patients  
**Why this is in your review:** Haiku AI-check issue only (sampled)  
**Routing:** cheap (score 1): default cheap tier (score 1 < 4); population spans children and adults

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Understanding asthma control and mental health in teenagers with asthma | Asthma control and mental health in teenagers with asthma, using questionnaires |
| goal | Understand how well teenagers with asthma are controlling their disease and how anxiety and depression relate to it. | Understand how well teenagers with asthma control their condition, and how their mood, anxiety and self-management skills relate to it. |
| description | Teenagers with asthma may have negative feelings about their treatment and long-term control, which can affect medication use and disease control. Researchers will ask teenagers with asthma to complete questionnaires on asthma control, anxiety, depression, self-management and readiness for adult care, and want to learn how these factors fit together. | Teenagers with asthma may feel negative emotions about long-term treatment, which can affect how regularly they take medicine and how well their asthma is controlled. Researchers will have teenagers complete questionnaires on asthma control, anxiety, depression, self-management and readiness for adult care, to learn more about these links. No treatment is given or changed. |
| Automatic flags (* = would escalate) | effect_without_hope_framing | effect_without_hope_framing |
| AI check | objective_misrepresented: Goal: "how anxiety and depression relate to it." Description: "want to learn how these fac | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07316049

**Registry title:** Construction and Evaluation of an Intelligent Decision System for Reperfusion Therapy in Acute Ischemic Stroke  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 2): default cheap tier (score 2 < 4); complex design: platform

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Procedure | Diagnostic research |
| short_title | AI decision support tool for clot-removing or clot-dissolving treatment in acute stroke | AI decision support tool to guide clot-treatment choices for people having an acute ischemic stroke |
| goal | Determine whether an AI-based decision support system can help doctors treat acute ischemic stroke patients with reperfusion therapy and improve recovery at 90 days. | Evaluate whether an AI-based decision support tool used by doctors can improve recovery in people having an acute ischemic stroke. |
| description | Doctors must decide quickly which stroke patients can safely receive clot-dissolving or clot-removal treatment, and the timing and safety checks involved are complex. Researchers hope a computer tool that gathers patient information, checks for contraindications and suggests guideline-based options could support these decisions and improve outcomes. | When a stroke is caused by a blocked blood vessel, doctors must quickly decide whether and how to restore blood flow, using many pieces of clinical and scan information. Researchers hope an AI tool that organizes this information and shows guideline-based options could support doctors in making these decisions, while the final treatment choice stays with the doctor. |
| Automatic flags (* = would escalate) | none | none |
| AI check | misleading_category: "category_label": "Procedure" | misleading_category: "category_label": "Diagnostic research" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07691411

**Registry title:** An Ecological Momentary Assessment Based Program to Support Self-Management for Post-stroke Patients  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Lifestyle |
| short_title | Smartphone app using real-time symptom tracking and AI to support self-care after stroke | Smartphone app with personalized self-care messages for people recovering from a stroke |
| goal | Evaluate whether a personalized self-care app can be practical and acceptable for stroke survivors. | Evaluate whether a smartphone self-care program using personalized messages is practical and can help stroke survivors manage mood, thinking and daily activities. |
| description | Stroke survivors can face depression, thinking difficulties and trouble with daily activities during recovery. Researchers hope that tracking these symptoms in real time and using computer analysis of the answers to suggest personalized self-care tips could help people better manage them. | Stroke survivors can face low mood, thinking difficulties and trouble with daily activities during recovery. Researchers hope an app that tracks symptoms through brief daily surveys and sends tailored self-care suggestions could help people manage these challenges themselves. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | objective_misrepresented: Evaluate whether a smartphone self-care program using personalized messages is practical a, phase_confusion: Evaluate whether a smartphone self-care program using personalized messages is practical a |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06987318

**Registry title:** A Study to Evaluate the Safety and Antiviral Activity of Two Human Monoclonal Antibodies (VRC07-523LS and PGT121.414.LS) During Analytic Treatment Interruption in Participants Living With HIV Who Initiated ART During Acute/Early HIV-1 Infection  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 3): default cheap tier (score 3 < 4); complex mechanism: monoclonal; early or combined phase (safety vs effectiveness framing); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine - Antiviral | Medicine - Immunotherapy |
| short_title | Lab-made antibody infusions to control HIV after pausing HIV medicines in people treated early | Two antibody infusions to help control HIV during a planned break from HIV medicine |
| goal | Determine whether two lab-made antibodies can safely help control HIV when HIV medicines are paused. | Evaluate whether two lab-made antibodies are safe and can help control HIV in people who pause their HIV medicines. |
| description | This trial focuses on people with HIV who began treatment during early infection and will have a planned pause in their HIV medicines. Researchers hope the two antibodies, given through a vein, could help keep the virus under control during such pauses. | People living with HIV usually need to take HIV medicines every day to keep the virus under control. Researchers hope these antibodies, given through a drip into a vein, could help the body keep the virus suppressed during a planned, closely monitored pause in those medicines. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | unsupported_claim: "Two antibody infusions to help control HIV during a planned break from HIV medicine", unsupported_claim: "People living with HIV usually need to take HIV medicines every day to keep the virus und |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT04513626

**Registry title:** HIV-1 Infected Patients, Phase II Trial, Dual Combination Doravirine/Raltegravir Open Label  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Medicine | Medicine - Antiviral |
| short_title | Switching HIV patients to a two-drug combination, doravirine plus raltegravir, to keep the virus suppressed | Two-drug HIV treatment (doravirine and raltegravir) for adults whose HIV is already controlled |
| goal | Determine whether switching HIV-positive patients with suppressed virus to a two-drug combination, doravirine plus raltegravir, can keep the virus under control. | Determine whether switching to a two-drug combination of doravirine and raltegravir keeps HIV under control in adults whose virus is already suppressed. |
| description | Long-term HIV treatment with three-drug regimens can cause side effects such as bone, kidney and heart problems, and can interact with other medicines people take. Researchers hope a simpler two-drug combination could keep the virus controlled while reducing these long-term risks. | People with HIV usually take three or more drugs for life, and researchers are concerned about long-term side effects and interactions with other medicines. Researchers hope a simpler two-drug combination could keep the virus controlled while using fewer drugs. |
| Automatic flags (* = would escalate) | none | none |
| AI check | unsupported_claim: Long-term HIV treatment with three-drug regimens can cause side effects such as bone, kidn | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06145841

**Registry title:** Metagenomic Next-Generation Sequencing Guides Anti-Infection Strategies  
**Why this is in your review:** models disagree on category  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4); thin record: stays on cheap tier; missing information is left out, not guessed

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Diagnostic research - Blood test | Diagnostic research - Genetic testing |
| short_title | Blood-based pathogen sequencing to guide treatment in AIDS patients with pneumonia or sepsis | Genetic sequencing of blood to find infection causes in people with AIDS and severe pneumonia or sepsis |
| goal | Evaluate whether blood sequencing detects infection-causing germs in AIDS patients with severe pneumonia or sepsis. | Evaluate whether a blood test that reads the genetic material of germs can help find the cause of severe infections in people with AIDS. |
| description | Choosing the right anti-infection treatment depends on finding the germ causing the infection, which can be difficult in people with AIDS who have severe pneumonia or sepsis. This study uses a test called metagenomic next-generation sequencing, which reads genetic material from a blood sample to look for germs. Researchers hope the test can help guide anti-infection treatment in real-world care. | Severe lung infections and blood poisoning (sepsis) in people with AIDS can be caused by many different germs, which can make the exact cause hard to identify. Researchers hope this test could help doctors detect the germs involved and guide which infection treatments are used. |
| Automatic flags (* = would escalate) | none | none |
| AI check | unsupported_claim: Choosing the right anti-infection treatment depends on finding the germ causing the infect | unsupported_claim: which can make the exact cause hard to identify |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06983769

**Registry title:** CPAP vs MAD for OSA in Patients With Cognitive Impairment. A Randomized Clinical Trial  
**Why this is in your review:** Haiku hard flag, models disagree on category  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Therapy | Procedure |
| short_title | Compare CPAP and a dental jaw device on thinking skills in sleep apnea patients with mild cognitive impairment | Breathing machine versus mouth device for sleep apnea in people with memory and thinking problems |
| goal | Compare CPAP, a mask-and-machine treatment for sleep apnea, with a dental device that holds the lower jaw forward to see which better improves thinking skills. | Compare a nighttime breathing mask machine with a custom mouth device for improving memory and thinking in people with sleep apnea and mild cognitive impairment. |
| description | Sleep apnea causes breathing to repeatedly pause during sleep, and it is linked to a higher risk of cognitive impairment. CPAP is the standard treatment, but some patients find it uncomfortable or hard to use, so researchers hope a custom-fitted dental device could offer a workable alternative that also helps protect memory and thinking. | Sleep apnea causes breathing to repeatedly stop during sleep, and many people find the standard breathing mask machine hard to use. Researchers hope a custom-fitted mouth device that moves the lower jaw forward could be another way to help protect memory and thinking in people with sleep apnea. |
| Automatic flags (* = would escalate) | claims_about_existing_treatments* (standard treatment, but some patients find it uncomfortable or hard) | none |
| AI check | none | misleading_category: "category_label": "Procedure" |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT07666412

**Registry title:** Assessment of Ovarian Reserve in the Treatment of Ovarian Endometrioma With Cystectomy or Argon Plasma Coagulation  
**Why this is in your review:** all checks clean (random sample)  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Surgery | Surgery |
| short_title | Argon plasma coagulation versus cyst removal for ovarian endometrioma cysts | Two surgical methods for ovarian endometriosis cysts, comparing effects on egg supply |
| goal | Compare argon plasma coagulation and cyst removal in preserving egg supply in women with ovarian endometrioma. | Compare two surgical methods, removing the cyst or burning its lining with an argon gas jet, for how well they protect egg supply in women with ovarian endometriosis cysts. |
| description | Endometriomas are cysts on the ovary that can gradually damage healthy ovarian tissue, and the usual surgery to remove them can also take away healthy tissue, reducing ovarian reserve. Researchers hope argon plasma coagulation, which uses a high-energy argon gas jet to vaporize the surface of the cyst, may preserve more of the ovary's remaining egg supply than cyst removal. | Surgery for endometriosis cysts on the ovary can remove healthy ovarian tissue and lower a woman's egg supply (ovarian reserve). Researchers hope the argon gas method, which treats only the cyst lining, may protect more healthy ovarian tissue than removing the cyst. |
| Automatic flags (* = would escalate) | none | none |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT04763993

**Registry title:** Reflux Disease After Gastric Bypass Versus Sleeve Gastrectomy in Morbid Obese Patients: an Italian Study  
**Why this is in your review:** Haiku hard flag  
**Routing:** cheap (score 0): default cheap tier (score 0 < 4)

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Surgery | Surgery |
| short_title | Gastric bypass versus sleeve gastrectomy for reflux in patients with obesity | Gastric bypass versus sleeve gastrectomy for acid reflux in adults with severe obesity |
| goal | Determine whether reflux disease worsens more after sleeve gastrectomy than after gastric bypass in people with obesity. | Compare whether gastric bypass or sleeve gastrectomy leads to better acid reflux outcomes in adults with severe obesity and reflux disease. |
| description | People with severe obesity who also have gastroesophageal reflux disease, where stomach acid flows back into the food pipe, often need weight-loss surgery. Researchers hope to learn which of two common operations is better for reflux in these patients, which could help guide the choice of surgery. | Adults with severe obesity often also have acid reflux, and weight-loss surgery may change how reflux behaves afterward. Researchers hope to learn whether one of these two stomach operations is less likely to worsen reflux. |
| Automatic flags (* = would escalate) | claims_condition_is_common* (common) | none |
| AI check | unsupported_claim: People with severe obesity who also have gastroesophageal reflux disease, where stomach ac, unsupported_claim: Researchers hope to learn which of two common operations is better for reflux in these pat | unsupported_claim: Adults with severe obesity often also have acid reflux |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

## NCT06683092

**Registry title:** Restarting Triple Therapy With Robust Monitoring for Adverse Events (RETRIAL)  
**Why this is in your review:** routed to Sonnet  
**Routing:** strong (score 5): 3 study arms; 3 interventions; population spans children and adults; 4 primary outcomes

| Field | Haiku | Sonnet |
|---|---|---|
| category_label | Observational study | Observational study |
| short_title | Monitoring mood, liver and thinking when restarting cystic fibrosis triple therapy | Monitoring mental health, brain function and liver health in people with cystic fibrosis restarting triple therapy |
| goal | Understand how often mental health problems, liver injury or thinking changes occur when people with cystic fibrosis start a newer triple-therapy medicine after side effects with an earlier one. | Understand how often mental health, thinking or liver problems return in people with cystic fibrosis who restart a triple-drug treatment after earlier side effects. |
| description | Some people with cystic fibrosis have had mental health symptoms or liver injury while taking one triple-therapy medicine, which led to lowering the dose or stopping it. This study follows people starting a newer triple-therapy medicine, using diaries, regular surveys, thinking tests and some liver tests to record mental health, liver and cognitive changes over time. | Some people with cystic fibrosis had mental health, thinking or liver problems while taking an earlier triple-drug treatment, which led to changes or stopping of their usual dose. This study follows people starting a newer triple-drug treatment, using daily diaries, surveys, thinking tests and liver blood tests, to learn how many have these problems again. No treatment is given as part of the study. |
| Automatic flags (* = would escalate) | effect_without_hope_framing | effect_without_hope_framing |
| AI check | none | none |

**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: 

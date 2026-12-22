# Chapter 24: Data Quality, Bias, and Missingness

**Book:** Criminal Networks Behind Hidden Markets  
**Book ID:** CR-002  
**Author:** Atul Pandey  
**Part:** III — Human, social, and economic consequences  
**Chapter:** 24 of 34  
**Planned main-text allocation:** approximately 4,000–4,500 words  
**Manuscript status:** First substantive draft  
**Evidence cut-off:** 22 December 2026  
**Editing status:** Requires independent methodological, subject, and copy editing

## Chapter purpose

Examine how data quality, selection processes, classification decisions, missing information, and institutional incentives shape the evidence used to study hidden markets. Explain common forms of bias and missingness, their effects on inference, and practical approaches to documentation, validation, linkage, and responsible disclosure.

## Central question

How can researchers distinguish a real change in hidden-market activity from changes in reporting, recording, measurement, and the people or events included in the data?

## Chapter argument

Data are not neutral records of reality. They are produced through institutions, definitions, technologies, human decisions, and constraints. Hidden markets intensify these problems because activity is concealed and the probability of detection varies across people, places, and periods. High-quality analysis must document how evidence was generated, examine who is missing, test the effects of classification and selection, protect sensitive information, and communicate conclusions that remain within the limits of the data.

## Manuscript

### 24.1 Data are produced, not simply found

A spreadsheet may appear to be a direct record of events, but its contents reflect a series of decisions. Someone defined the event, determined which fields to collect, designed the form, selected a reporting channel, entered the record, assigned a category, and decided whether it met the threshold for inclusion. Data may then be cleaned, linked, aggregated, or revised before an analyst receives them. Each stage can introduce error or shape what becomes visible.

This is particularly important in the study of hidden markets. An event may be concealed from authorities, reported but not recorded, recorded under a different offence, or identified only after a long investigation. Different agencies may observe separate stages of the same activity. One institution may count an incident, another a person, and another a case. A record may change category when new evidence becomes available. A national dataset may exclude local incidents that were never transmitted to the central system.

A data-quality problem is not necessarily evidence of misconduct. It may result from limited resources, poor training, incompatible systems, unclear definitions, or technical failure. But the effect on analysis can be similar: the observed data do not represent the full phenomenon. Researchers must therefore examine the production process rather than assume that a large dataset is automatically reliable.

The distinction between data quality and data quantity matters. A dataset with millions of records can contain systematic omissions, duplicates, invalid values, or inconsistent categories. A smaller dataset collected with clear definitions and quality controls may answer a narrow research question more reliably. The purpose is not to maximise the number of rows. It is to understand what each row represents and whether the collection process supports the intended conclusion.

A good research report describes the data-generating process in plain language. It states who collected the information, why it was collected, what population it covers, which events are included, and what transformations were applied. It also records known changes to the system. Without this information, a reader cannot distinguish a finding about the world from a feature of the database.

### 24.2 Quality dimensions: accuracy, completeness, consistency, and timeliness

Data quality has several dimensions. Accuracy concerns whether a recorded value represents the event or characteristic it is intended to describe. Completeness concerns whether the required information is present. Consistency concerns whether definitions and formats are applied in the same way across records and periods. Timeliness concerns whether the information is available soon enough for its intended use. Validity concerns whether a value follows the rules and meaning of the field. Uniqueness concerns whether the same event or person has been recorded more than once when the unit of analysis requires a single record.

These dimensions can conflict. A rapid incident-reporting system may be timely but contain incomplete details. A detailed court dataset may be more thoroughly verified but appear years after the underlying event. A national database may use a consistent code while local institutions interpret the category differently. A dataset may be accurate for detected cases and still be unsuitable for estimating total prevalence.

The International Classification of Crime for Statistical Purposes provides a common framework for classifying crime statistics across administrative and survey sources. It was endorsed by the United Nations Statistical Commission in 2015 and is intended to support consistent statistical collection and analysis (UNODC 2015). A shared classification improves comparability, but it does not automatically harmonise the entire process. Countries can still differ in legal definitions, reporting rules, collection stages, counting units, and institutional coverage.

The importance of these differences is visible in Eurostat's documentation. European crime statistics reflect information recorded by national authorities, and comparisons can be affected by differences in legal systems, definitions, organisation of police and courts, recording stages, statistical units, counting rules, and reporting rates (Eurostat 2026). A common table does not remove those differences. It makes them easier to examine if the metadata are sufficiently detailed.

A practical quality audit begins with a question: what would make this dataset unsuitable for the claim being made? If the study seeks to estimate total victimisation, a police-only dataset is insufficient. If it seeks to compare convictions, prosecution records are not a substitute for final court outcomes. If it seeks to estimate the value of a market, seizure records without information about inspection intensity cannot provide a direct total. Quality is purpose-specific.

### 24.3 Selection bias and the missing population

Selection bias occurs when the people, events, or organisations included in a dataset differ systematically from those that are not included. In hidden-market research, this is a major risk because the chance of being observed may depend on location, social status, industry, gender, age, access to services, enforcement priorities, and the nature of the activity.

People who report harm are not necessarily representative of everyone who experiences it. Those who trust authorities, have access to legal assistance, or are connected to support services may be more likely to appear in records. People who fear deportation, retaliation, detention, family separation, or loss of income may avoid reporting. A service-based sample can be valuable for understanding the experiences of service users, but it cannot automatically describe all affected people.

Enforcement data have a different selection process. Police may focus on visible locations, particular offences, known groups, or areas where operations are easier to conduct. Customs agencies inspect a portion of shipments. Labour inspectors visit workplaces according to available resources and risk priorities. These decisions are often necessary, but they affect the records that result. A rise in recorded cases may reflect a new inspection programme rather than a sudden increase in the underlying activity.

Selection bias can distort relationships as well as totals. Suppose a study examines whether a particular characteristic is associated with victim identification. If people with that characteristic are more likely to be referred to services, the study may find an association that partly reflects referral practices. The association may be real within the dataset, but its interpretation as a general risk factor would be unjustified.

Researchers should identify the target population and compare it with the observed sample. Useful questions include who could not be reached, who declined, which locations were excluded, and whether access depended on an institution or intermediary. Where possible, analysts can compare sample characteristics with independent population data, apply weighting when the assumptions are defensible, and conduct sensitivity analysis for groups that are missing. Weighting cannot repair a dataset when the probability of inclusion is unknown or when the omitted group is fundamentally different.

### 24.4 Under-reporting, over-recording, and the measurement of detection

Under-reporting occurs when an event does not reach the authority or data system responsible for recording it. Reasons may include fear, shame, lack of awareness, distrust, cost, language barriers, dependence on an offender, or the belief that reporting will not help. A victim may not recognise the experience as an offence. A business may not report counterfeiting because of reputational concerns. A worker may avoid a complaint because an employer controls housing or immigration support.

Over-recording can also occur. A single event may be entered more than once; an incident may be classified prematurely; a person may be counted in multiple administrative systems; or an operation may generate several records for one underlying offence. Some databases count offences, others count cases, and others count people. If a report adds these figures without checking overlap, the result can be inflated.

The problem is not solved by assuming that one source is always more truthful. Police records may be detailed about events that are detected, but they do not capture all unreported offences. Surveys may reveal unreported experiences but can miss people outside the sampling frame or those who do not disclose. Service-provider data may describe people receiving assistance but omit those who do not reach the service. Each source has a particular observation window.

The United Nations' metadata for SDG indicator 16.2.2 states that detected victims of trafficking are currently used because regularly collected estimates of undetected victims are unavailable for most countries. It cautions that detected-victim figures do not measure the actual level of trafficking and that trends may be influenced by law-enforcement practice, legislation, and detection patterns (United Nations Statistics Division 2024). This is a clear example of why the word "detected" must remain visible in reporting.

A change in reporting may itself be important. If a new hotline makes complaints safer, recorded incidents may increase even while harm remains stable or begins to decline. If a service closes, fewer victims may appear in the data even though exploitation continues. Analysts should treat changes in the reporting system as explanatory variables, not as background administrative details.

Where possible, the study should report both activity and observation intensity. For example, seizure counts can be accompanied by inspection volume; labour violations by the number and type of inspections; and victim identifications by the coverage of participating authorities or services. These measures do not fully solve the problem, but they help distinguish enforcement effort from underlying prevalence.

### 24.5 Missing data and the reasons information is absent

Missing data are often described as a technical inconvenience. In fact, missingness can reveal how institutions operate and who is excluded. A field may be blank because the question was not asked, the respondent refused, the information was unknown, the record was not updated, the system did not allow a response, or the institution deliberately withheld sensitive details. These reasons have different implications.

A standard statistical distinction is between data missing completely at random, missing at random conditional on observed information, and data missing not at random. In plain terms, information is completely at random when its absence is unrelated to the characteristics being studied. It is missing at random when the absence can be explained by information already observed. It is missing not at random when the probability of being missing depends on the unobserved value itself or on a factor that has not been adequately measured.

Hidden-market studies frequently face the third situation. Victims who fear retaliation may be less likely to disclose particular details. Officials may be reluctant to record information that could expose institutional failures. Businesses may omit information that could damage their reputation. An offender's role may remain unknown because the person with the information cannot safely disclose it. Treating these omissions as random can produce biased conclusions.

Deleting all records with missing values is rarely a neutral solution. It can remove the very people or events that are most difficult to observe. Replacing missing values with an average can reduce variation and create artificial patterns. Statistical imputation may be useful under stated assumptions, but it cannot create knowledge where there is no reliable basis for estimating the missing value.

The correct response begins with documentation. A data dictionary should distinguish "not applicable," "not known," "not asked," "refused," "withheld for protection," and "system missing" where those categories can be recorded safely. Researchers should report the proportion of missing information for important fields and examine whether missingness varies by group, location, agency, or period.

Sensitivity analysis can show how conclusions change under plausible assumptions about missing cases. A report may present a lower-bound estimate based on confirmed cases and one or more scenarios that explore possible unobserved cases. Scenarios should be labelled as scenarios, not observations. Where no defensible assumptions are available, the limitation should remain explicit.

### 24.6 Classification changes, legal change, and time-series breaks

A time series is useful only if the categories and recording process remain sufficiently comparable. A new law may create an offence, expand a definition, or change the threshold for recording. An agency may redesign its form, merge categories, adopt an international classification, or introduce a digital reporting system. A policy initiative may encourage officials to identify cases that were previously recorded differently.

Such changes can produce a visible jump in the data without a matching change in underlying activity. If trafficking cases were previously recorded under separate offences and later grouped under a specific trafficking code, a rise in the new category may reflect improved classification. If a country changes its definition of organised crime, a historical comparison may no longer be straightforward.

Researchers should identify breaks in the series and record the date and nature of the change. Where possible, a bridge table can show how old categories correspond to new ones. Where exact reconciliation is impossible, the report should avoid presenting the whole series as continuous. A chart should mark the point at which the measurement system changed.

International comparison has similar challenges. The same term may have different legal meanings in different countries. A crime may be defined by conduct in one jurisdiction and by a narrower set of elements in another. A case may be counted when reported, when investigated, when charged, or when adjudicated. The number of recorded incidents per 100,000 people can therefore reflect both incidence and the design of the criminal justice system.

Common statistical classifications help. They do not eliminate the need to compare operational definitions, data sources, time periods, populations, and counting rules. A good comparative study uses a common conceptual measure where possible and explains residual differences where it is not.

### 24.7 Administrative linkage, deduplication, and privacy

Linking datasets can reveal relationships that are invisible in a single source. A labour inspection record may be connected to a court case, a company registry, or a compensation claim. A shipment seizure may be linked to trade records and a product safety alert. A health outcome may be compared with a public-health intervention. Linkage can reduce duplication and improve analysis, but it also increases privacy and security risks.

A linked dataset may expose personal relationships, locations, immigration status, employment details, health information, or alleged criminal conduct. If used carelessly, it can enable profiling, retaliation, or discrimination. The fact that information exists in a public record does not mean that unrestricted aggregation is ethically harmless. Combining separate records can create a new and sensitive profile.

Data linkage should have a clear legal basis and defined purpose. Researchers should use the minimum information necessary, separate direct identifiers from analytical records, restrict access, record access events, set retention periods, and assess re-identification risk before publication. Where a trusted third party can perform linkage without disclosing identifiers to the research team, that arrangement may reduce exposure.

Deduplication is also not always straightforward. Two records may refer to the same person, different people with similar names, or separate events involving the same person. Automated matching can produce false matches, particularly where names are transliterated, identity documents are inconsistent, or records use different dates and locations. A matched record should carry a measure of certainty or a clear indication of the matching method. Uncertain matches should not be treated as confirmed links.

Data should be shared according to purpose and authority. A research agreement should specify what can be shared, with whom, for how long, and under what safeguards. Access should not be expanded simply because a technical connection is available. Data protection is particularly important where a person could face harm if their identity or location becomes known.

### 24.8 Algorithmic systems and the amplification of bias

Digital systems can improve data processing, but they do not remove the limits of the information on which they depend. A risk model trained on past enforcement records may learn where police previously concentrated attention rather than where offending is most prevalent. A system that ranks locations using seizure data may direct more inspections to places that were already inspected frequently. The resulting data can reinforce the original pattern.

This is a feedback loop. The model influences where institutions look; the institutions collect more data in those places; and the new data appear to validate the model. Unless independent information is used to examine the process, the system can convert historical enforcement priorities into an apparently objective risk score.

Bias can also enter through the target variable. If the model predicts arrest, it may learn who is likely to be arrested, not who is likely to commit an offence. If it predicts a recorded complaint, it may learn which people have access to complaint channels. If it predicts a seizure, it may learn inspection patterns. The name of the model's target should accurately describe what is being predicted.

Automated classification can also mishandle language, local terminology, names, or context. Records from multilingual settings may be translated inconsistently. People may be incorrectly classified because the system cannot distinguish a victim, witness, suspect, and service user. Human review is necessary, especially where an automated result could affect an individual's access to services, investigation, employment, or liberty.

The appropriate response is not to reject every automated method. It is to require clear documentation, independent validation, tests across relevant groups, human oversight, appeal or correction mechanisms, and a prohibition on treating a risk score as proof of conduct. The system should be evaluated against the decision it actually supports and the harms that could follow from error.

### 24.9 A practical data-quality audit

A research team can begin with a structured audit before conducting complex analysis. The first stage is to define the target population, concept, period, geography, and unit of analysis. The second is to review the source: who collected it, under what authority, using which form or system, and with what reporting incentives. The third is to inspect the data dictionary, category definitions, counting rules, date fields, and known revisions.

The fourth stage is to test the records. Checks can identify impossible dates, invalid categories, inconsistent values, duplicate records, unusual missingness, and abrupt changes in frequency. These checks should be documented and reproducible. Outliers should not be deleted merely because they appear unusual; they may represent rare but important events. Corrections should retain an audit trail.

The fifth stage is to examine selection and missingness. Analysts should ask which groups are absent, whether reporting probability differs across the sample, and whether the observed cases depend on access to institutions. The sixth stage is to compare independent sources and assess whether apparent trends survive different definitions or plausible assumptions. The final stage is to prepare a clear statement of limitations and ensure that publication does not create avoidable privacy risks.

An audit does not make weak data strong. It makes the weaknesses visible and helps determine which claims remain supportable. A dataset may be fit for describing the characteristics of recorded cases while being unfit for estimating prevalence. It may support a local case study but not a national ranking. It may be useful for detecting a change in reporting while unable to identify a change in underlying activity.

### 24.10 From data quality to responsible knowledge

The central lesson is that missingness and bias are not peripheral problems in hidden-market research. They shape what becomes known. People who cannot safely disclose information, places where agencies have limited capacity, markets that shift across jurisdictions, and institutions that record similar events differently all affect the evidence.

Responsible research does not treat every blank as random, every record as accurate, or every difference in a time series as a change in offending. It documents definitions, collection, selection, linkage, revision, and uncertainty. It also protects the people whose information makes the research possible.

The next chapter moves from the technical limits of evidence to comparative regional case studies. It will examine how markets and institutions differ across settings and why comparison should illuminate context rather than turn countries into simple rankings.

## Chapter references

Eurostat. 2026. “Crime and Criminal Justice: Information on Data” and “Crime Statistics.” European Commission. Accessed 22 December 2026. https://ec.europa.eu/eurostat/web/crime.

United Nations Economic Commission for Europe and United Nations Office on Drugs and Crime. 2010. *Manual on Victimization Surveys*. Geneva: United Nations. https://unece.org/statistics/publications/manual-victimization-surveys.

United Nations Statistics Division. 2024. *SDG Indicator 16.2.2 Metadata: Detected Victims of Human Trafficking*. Last updated 29 July 2024. New York: United Nations. https://unstats.un.org/sdgs/metadata/files/Metadata-16-02-02.pdf.

United Nations Office on Drugs and Crime. 2015. *International Classification of Crime for Statistical Purposes, Version 1.0*. Vienna: United Nations. https://www.unodc.org/unodc/en/data-and-analysis/statistics/iccs.html.

United Nations Office on Drugs and Crime. 2025. *Data UNODC: Metadata Information—Trafficking in Persons*. Vienna: United Nations. https://data.unodc.org/sites/dataunodc.un.org/files/metadata_trafficking_in_persons.pdf.

---

**Chapter completion:** First substantive draft submitted for methodological and editorial review.  
**Main-text word count:** To be measured by repository verification.  
**Release status:** Not complete; independent statistical review, data-source validation, and copy editing remain required.

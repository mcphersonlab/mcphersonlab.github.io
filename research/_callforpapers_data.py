# Call for papers data shared between callforpapers.qmd and index.qmd
# Update this file to modify call for papers information

from datetime import datetime
from pathlib import Path
import re

call_for_papers = [
    {
        "journal": "Journal of Translational Medicine",
        "impact": "7.5",
        "due_date": "2026-01-21",
        "topic": "Computational Modelling and Network Medicine in Drug Toxicology and Clinical Pharmacovigilance",
        "website": "https://link.springer.com/collections/eabdigafhj",
        "projects": [""]
    },
    {
        "journal": "npj Drug Discovery",
        "impact": "N/A",
        "due_date": "2026-04-30",
        "topic": "Drug discovery of ion channels",
        "website": "https://www.nature.com/npjdrugdiscov/collections",
        "projects": []
    },
    {
        "journal": "npj Drug Discovery",
        "impact": "N/A",
        "due_date": "2026-09-30",
        "topic": "Drug discovery at G Protein-Coupled Receptors",
        "website": "https://www.nature.com/collections/gfaahhfcaj",
        "projects": []
    },
    {
        "journal": "Scientific Data",
        "impact": "4.0",
        "due_date": "2026-07-22",
        "topic": "Data to support drug discovery",
        "website": "https://www.nature.com/collections/efidabcffj",
        "projects": [""]
    },
    {
        "journal": "International Journal of Educational Technology in Higher Education",
        "impact": "16.7",
        "due_date": "2026-03-01",
        "topic": "Credentials in Artificial Intelligence: International Perspectives on Transforming Teaching and Learning in Higher Education",
        "website": "https://link.springer.com/collections/cgfhfcafai",
        "projects": [""]
    },
    {
        "journal": "International Journal of Educational Technology in Higher Education",
        "impact": "16.7",
        "due_date": "2026-05-31",
        "topic": "Human Interaction with Gen AI Across Learning and Teaching Processes in Higher Education",
        "website": "https://link.springer.com/collections/iddjabccja",
        "projects": [""]
    },
    {
        "journal": "Humanities and Social Sciences Communications",
        "impact": "3.9",
        "due_date": "2026-07-09",
        "topic": "Innovation, AI, and education",
        "website": "https://www.nature.com/collections/gffbgaahgb",
        "projects": [""]
    },
    {
        "journal": "Scientific Data",
        "impact": "4.0",
        "due_date": "2026-08-19",
        "topic": "Datasets in Education",
        "website": "https://www.nature.com/collections/gcgjjfihgg",
        "projects": [""]
    },
    {
        "journal": "npj Digital Medicine",
        "impact": "15.1",
        "due_date": "2026-07-24",
        "topic": "Transforming Medical Education through Artificial Intelligence",
        "website": "https://www.nature.com/collections/ehadbhgiji",
        "projects": [""]
    },
    {
        "journal": "npj Antimicrobials and Resistance",
        "impact": "8.7",
        "due_date": "2026-07-08",
        "topic": "Antimicrobials and Resistance in the Food Chain",
        "website": "https://www.nature.com/collections/bbeihchhgf",
        "projects": ["https://github.com/mcphersonlab/amr-env-food"]
    },
    {
        "journal": "npj Digital Medicine/npj Digital Public Health",
        "impact": "15.1",
        "due_date": "2026-05-15",
        "topic": "AI for Population Medicine and Public Health",
        "website": "https://www.nature.com/collections/jaibcfdhef",
        "projects": ["https://github.com/mcphersonlab/ai-forecast-influenza", 
                     "https://github.com/mcphersonlab/ai-microbiome-transmission"]
    },
    {
        "journal": "npj Genomic Medicine",
        "impact": "4.8",
        "due_date": "2026-03-28",
        "topic": "The microbiome in precision medicine",
        "website": "https://www.nature.com/collections/iaadjjbbea",
        "projects": []
    },
    {
        "journal": "BMC Medicine",
        "impact": "10.0",
        "due_date": "2026-03-29",
        "topic": "Diabetes and infectious disease",
        "website": "https://link.springer.com/collections/feijedifdj",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2025-12-31",
        "topic": "Viral hepatitis",
        "website": "https://www.nature.com/collections/abidffbfch",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-03-31",
        "topic": "Infection and cancer",
        "website": "https://www.nature.com/collections/ihdbhcefif",
        "projects": []
    },
    {
        "journal": "BMC Microbiology",
        "impact": "4.2",
        "due_date": "2026-01-09",
        "topic": "Artificial intelligence and machine learning applications in microbiology",
        "website": "https://link.springer.com/collections/bbiccggggj",
        "projects": ["https://github.com/mcphersonlab/MicroSCOPE"]
    },
    {
        "journal": "npj Digital Medicine",
        "impact": "15.1",
        "due_date": "2026-01-10",
        "topic": "Economics of AI in Healthcare",
        "website": "https://www.nature.com/collections/cbebcjddei",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-01-14",
        "topic": "Health policy and systems research",
        "website": "https://www.nature.com/ncomms/calls-for-papers",
        "projects": []
    },
    {
        "journal": "npj Antimicrobials and Resistance",
        "impact": "8.7",
        "due_date": "2026-04-15",
        "topic": "Pathogen Drug Permeability",
        "website": "https://www.nature.com/npjamar/calls-for-papers",
        "projects": []
    },
    {
        "journal": "npj Biofilms and Microbiomes",
        "impact": "9.3",
        "due_date": "2026-05-20",
        "topic": "Natural bioactives, Gut microbiome, and human metabolism",
        "website": "https://www.nature.com/collections/ihecbjhhdd",
        "projects": ["https://github.com/mcphersonlab/mgx-mbx-glp-1"]
    },
    {
        "journal": "BMC Microbiology",
        "impact": "4.2",
        "due_date": "2026-05-20",
        "topic": "Advances in microbial ecology",
        "website": "https://link.springer.com/collections/ddbhjfadca",
        "projects": ["https://github.com/mcphersonlab/MicrobiomeHUES"]
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-05-31",
        "topic": "Therapies for cystic fibrosis",
        "website": "https://www.nature.com/collections/jhbbbdafac",
        "projects": ["https://github.com/mcphersonlab/amr-pseudomonas-aeruginosa"]
    },
    {
        "journal": "Nature Communications/Nature Structural & Molecular Biology",
        "impact": "15.7",
        "due_date": "2026-11-30",
        "topic": "Artificial Intelligence Methodology in Structural Biology",
        "website": "https://www.nature.com/collections/jbdjhghacg",
        "projects": ["https://github.com/mcphersonlab/ai-structural-biology"]
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-02-28",
        "topic": "Computational methodology for drug discovery",
        "website": "https://www.nature.com/collections/dhcgiaigac",
        "projects": ["https://github.com/mcphersonlab/ai-forecast-pharmacology"]
    },
    {
        "journal": "Nature Microbiology/Nature Health",
        "impact": "19.4",
        "due_date": "2026-09-01",
        "topic": "Climate change and infectious diseases",
        "website": "https://www.nature.com/collections/bagaffbjja",
        "projects": ["https://github.com/mcphersonlab/EarthEpi", 
                     "https://github.com/mcphersonlab/StormPath"]
    },
    {
        "journal": "BMC Medicine",
        "impact": "10.0",
        "due_date": "2026-03-02",
        "topic": "Climate change and human health",
        "website": "https://link.springer.com/collections/idgcedfhia",
        "projects": ["https://github.com/mcphersonlab/EarthEpi", 
                     "https://github.com/mcphersonlab/StormPath"]
    },
    {
        "journal": "Nature Microbiology/Nature Medicine",
        "impact": "19.4 / 87.3",
        "due_date": "2026-03-11",
        "topic": "The clinical microbiome",
        "website": "https://www.nature.com/collections/cajbgagjib",
        "projects": ["https://github.com/mcphersonlab/mgx-mbx-abx-cdi", 
                     "https://github.com/mcphersonlab/mgx-abx-healthy", 
                     "https://github.com/mcphersonlab/mgx-clostridioides-difficile"]
    },
    {
        "journal": "npj Digital Medicine",
        "impact": "15.1",
        "due_date": "2026-07-12",
        "topic": "Impact of agentic AI on care delivery",
        "website": "https://www.nature.com/collections/ghaghgcbei",
        "projects": []
    },
    {
        "journal": "npj Antimicrobials and Resistance",
        "impact": "8.7",
        "due_date": "2026-06-24",
        "topic": "Cracking the code of AMR: resistance genomics",
        "website": "https://www.nature.com/collections/cfbjiegbcg",
        "projects": ["https://github.com/mcphersonlab/amr-klebsiella-pneumoniae", 
                     "https://github.com/mcphersonlab/amr-enterococcus-faecium", 
                     "https://github.com/mcphersonlab/amr-acinetobacter-baumannii"]
    },
    {
        "journal": "Tropical Medicine and Health",
        "impact": "3.5",
        "due_date": "2026-03-25",
        "topic": "Exploring the New Frontier in Tropical Medicine with Computational Intelligence, AI, and IoT Integration for Healthcare",
        "website": "https://link.springer.com/collections/hfjhadfjeh",
        "projects": []
    },
    {
        "journal": "Scientific Data",
        "impact": "4.0",
        "due_date": "2026-03-26",
        "topic": "Data on Science and Innovation Processes, Outputs and Outcomes",
        "website": "https://www.nature.com/collections/ijdfjejjeh",
        "projects": []
    },
    {
        "journal": "ACS Infectious Diseases",
        "impact": "3.8",
        "due_date": "2026-07-31",
        "topic": "Artificial intelligence for next-generation anti-infective discovery",
        "website": "https://axial.acs.org/medicinal-chemistry/call-for-papers-artificial-intelligence-for-next-generation-anti-infective-discovery",
        "projects": ["https://github.com/mcphersonlab/ai-amr"]
    },
    {
        "journal": "npj Antimicrobials and Resistance",
        "impact": "8.7",
        "due_date": "2026-07-07",
        "topic": "Data Science, AI and Machine Learning Approaches to AMR",
        "website": "https://www.nature.com/collections/eecajaidbe",
        "projects": ["https://github.com/mcphersonlab/ai-amr", 
                     "https://github.com/mcphersonlab/MicroSCOPE"]
    },
    {
        "journal": "Journal of Chemical Theory and Computation (JCTC)",
        "impact": "6.4",
        "due_date": "2026-04-30",
        "topic": "Call For Papers: 100 Years of Quantum Mechanics—All About Molecules",
        "website": "https://axial.acs.org/theoretical-and-computational-chemistry/call-for-papers-100-years-of-quantum-mechanics-all-about-molecules",
        "projects": []
    },
    {
        "journal": "Journal of Medicinal Chemistry",
        "impact": "6.8",
        "due_date": "2026-04-30",
        "topic": "Pharmaceutical Innovation and Global Health: Breakthroughs and Future",
        "website": "https://axial.acs.org/medicinal-chemistry/call-for-papers-pharmaceutical-innovation-and-global-health-breakthroughs-and-future",
        "projects": []
    },
    {
        "journal": "ACS Infectious Diseases/ACS Medicinal Chemistry Letters/ACS Pharmacology & Translational Science/Journal of Medicinal Chemistry",
        "impact": "3.8 / 4.0 / 3.7 / 6.8",
        "due_date": "2026-09-30",
        "topic": "Medicinal Chemistry and Pharmacology of Antiviral Drugs",
        "website": "https://axial.acs.org/medicinal-chemistry/call-for-papers-medicinal-chemistry-and-pharmacology-of-antiviral-drugs",
        "projects": []
    },
    {
        "journal": "British Journal of Pharmacology",
        "impact": "7.7",
        "due_date": "2026-05-01",
        "topic": "Virtual Cell Models and AI in Drug Discovery",
        "website": "https://bpspubs.onlinelibrary.wiley.com/hub/call-for-papers",
        "projects": ["https://github.com/mcphersonlab/ai-forecast-pharmacology"]
    },
    {
        "journal": "Nature Cancer/Communications Medicine/Communications Biology/Scientific Reports",
        "impact": "15.7",
        "due_date": "2026-05-19",
        "topic": "Global Cancer Care: Obstacles, Solutions, and Impact on Survivorship",
        "website": "https://www.nature.com/collections/haifcgbgah",
        "projects": []
    },
    {
        "journal": "Genome Biology",
        "impact": "9.4",
        "due_date": "2026-05-29",
        "topic": "Biology of drug resistance and tolerance in bacteria, viruses, fungi",
        "website": "https://link.springer.com/collections/bjhecaieha",
        "projects": []
    },
    {
        "journal": "Journal of Bacteriology",
        "impact": "3.2",
        "due_date": "2026-05-31",
        "topic": "Biofilms",
        "website": "https://journals.asm.org/asm-calls-for-papers",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-05-31",
        "topic": "Mechanistic insights into human host and microbiome interactions",
        "website": "https://www.nature.com/collections/ihcfhcieic",
        "projects": ["https://github.com/mcphersonlab/mgx-immunol-regulatory-t-cells"]
    },
    {
        "journal": "Journal of Chemical Theory and Computation (JCTC)",
        "impact": "6.4",
        "due_date": "2026-06-01",
        "topic": "Modeling the Impact of Protein Mutations on Chemical Reactions for Biochemistry, Protein Engineering, and Drug Discovery",
        "website": "https://axial.acs.org/theoretical-and-computational-chemistry/call-for-papers-modeling-the-impact-of-protein-mutations-on-chemical-reactions-for-biochemistry-protein-engineering-and-drug-discovery",
        "projects": []
    },
    {
        "journal": "npj Digital Medicine",
        "impact": "15.1",
        "due_date": "2026-06-03",
        "topic": "Evaluating the real-world clinical performance of AI",
        "website": "https://www.nature.com/collections/hcdeibadid",
        "projects": []
    },
    {
        "journal": "npj Viruses",
        "impact": "N/A",
        "due_date": "2026-06-12",
        "topic": "Viruses and cancers",
        "website": "https://www.nature.com/collections/bfaffbjija",
        "projects": []
    },
    {
        "journal": "Microbiome",
        "impact": "12.7",
        "due_date": "2026-06-16",
        "topic": "Microbiome and Reproductive Health",
        "website": "https://link.springer.com/collections/fbfahacdhi",
        "projects": []
    },
    {
        "journal": "BMC Medical Research Methodology",
        "impact": "5.2",
        "due_date": "2026-06-18",
        "topic": "Impact of AI on medical research",
        "website": "https://link.springer.com/collections/cdieieiacj",
        "projects": []
    },
    {
        "journal": "npj Genomic Medicine",
        "impact": "4.8",
        "due_date": "2026-06-23",
        "topic": "Artificial Intelligence in Genomic Medicine",
        "website": "https://www.nature.com/npjgenmed/calls-for-papers",
        "projects": ["https://github.com/mcphersonlab/ai-amr", 
                     "https://github.com/mcphersonlab/ai-microbiome-transmission"]
    },
    {
        "journal": "Antimicrobial Resistance & Infection Control",
        "impact": "5.5",
        "due_date": "2026-06-25",
        "topic": "What is new in the prevention, diagnosis, and treatment of hospital-acquired pneumonia?",
        "website": "https://link.springer.com/collections/bgbhjabeba",
        "projects": ["https://github.com/mcphersonlab/tx-cap"]
    },
    {
        "journal": "BMC Immunology",
        "impact": "3.1",
        "due_date": "2026-06-26",
        "topic": "Fungal infections",
        "website": "https://link.springer.com/collections/ddhfibjigd",
        "projects": ["https://github.com/mcphersonlab/amr-candida-auris", 
                     "https://github.com/mcphersonlab/amr-aspergillus-fumigatus", 
                     "https://github.com/mcphersonlab/amr-lomentospora-prolificans"]
    },
    {
        "journal": "Journal of Epidemiology and Global Health",
        "impact": "6.1",
        "due_date": "2026-06-26",
        "topic": "Infectious disease outbreak in conflict-driven displacement",
        "website": "https://link.springer.com/collections/dijaajbcjh",
        "projects": []
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2026-06-30",
        "topic": "Infectious disease management in infants and children",
        "website": "https://link.springer.com/collections/jibcibadih",
        "projects": []
    },
    {
        "journal": "AAPS Open",
        "impact": "N/A",
        "due_date": "2026-06-30",
        "topic": "Artificial Intelligence and Computational Tools in Drug Development",
        "website": "https://link.springer.com/collections/ifeeeaadce",
        "projects": ["https://github.com/mcphersonlab/ai-amr", 
                     "https://github.com/mcphersonlab/ai-forecast-pharmacology"]
    },
    {
        "journal": "ACS Infectious Diseases",
        "impact": "3.8",
        "due_date": "2026-06-30",
        "topic": "Celebrating 80 years of the β-lactam Nobel Prize",
        "website": "https://axial.acs.org/medicinal-chemistry/call-for-papers-celebrating-80-years-of-the-beta-lactam-nobel-prize",
        "projects": []
    },
    {
        "journal": "ACS Infectious Diseases",
        "impact": "3.8",
        "due_date": "2026-06-30",
        "topic": "Nontuberculous Mycobacterial (NTM) Pathogens ─ Biology, Infection, and Drug Discovery",
        "website": "https://axial.acs.org/medicinal-chemistry/call-for-papers-nontuberculous-mycobacterial-ntm-pathogens-biology-infection-and-drug-discovery",
        "projects": []
    },
    {
        "journal": "JASMS",
        "impact": "N/A",
        "due_date": "2026-06-30",
        "topic": "<a href='https://axial.acs.org/analytical-chemistry/call-for-papers-mass-spectrometry-in-microbial-sciences' target='_blank' style='color: #007bff;'>Call for Papers: Mass Spectrometry in Microbial Sciences</a>",
        "website": "https://axial.acs.org/analytical-chemistry/call-for-papers-mass-spectrometry-in-microbial-sciences",
        "projects": []
    },
    {
        "journal": "BMC Public Health",
        "impact": "4.2",
        "due_date": "2026-07-03",
        "topic": "Appropriate use of antibiotics: public health strategies, knowledge, and practice gaps",
        "website": "https://link.springer.com/collections/jbeiehebjj",
        "projects": []
    },
    {
        "journal": "Humanities and Social Sciences Communications",
        "impact": "3.9",
        "due_date": "2026-07-07",
        "topic": "The economics of social mobility",
        "website": "https://www.nature.com/collections/gcdcdcfbce",
        "projects": []
    },
    {
        "journal": "Human Genomics",
        "impact": "4.3",
        "due_date": "2026-07-15",
        "topic": "Artificial Intelligence in Omics and Translational Research",
        "website": "https://link.springer.com/collections/dfaifjhcej",
        "projects": ["https://github.com/mcphersonlab/ai-amr"]
    },
    {
        "journal": "Cardiovascular Diabetology",
        "impact": "10.6",
        "due_date": "2026-07-15",
        "topic": "Cardiometabolic and Hepatic Interconnections: From Mechanisms to Clinical Implications",
        "website": "https://link.springer.com/collections/dieeaahafg",
        "projects": []
    },
    {
        "journal": "npj Biofilms and Microbiomes",
        "impact": "9.3",
        "due_date": "2026-07-15",
        "topic": "Gut microbiome-virome dynamics and interactions",
        "website": "https://www.nature.com/npjbiofilms/calls-for-papers",
        "projects": ["https://github.com/mcphersonlab/mgx-virome"]
    },
    {
        "journal": "BMC Microbiology",
        "impact": "4.2",
        "due_date": "2026-07-16",
        "topic": "Mycobacteria: advances in physiology and mycobacterial diseases research",
        "website": "https://link.springer.com/collections/bajaefecgf",
        "projects": ["https://github.com/mcphersonlab/amr-mycobacterium-tuberculosis"]
    },
    {
        "journal": "BMC Genomics",
        "impact": "4.2",
        "due_date": "2026-07-20",
        "topic": "Genomics of human pathogens",
        "website": "https://link.springer.com/collections/iaeiigfdid",
        "projects": []
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2026-07-20",
        "topic": "Urinary tract infections in older patients",
        "website": "https://link.springer.com/collections/aiffadagdf",
        "projects": ["https://github.com/mcphersonlab/tx-uuti"]
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2026-07-20",
        "topic": "Hepatitis virus infections and treatment",
        "website": "https://link.springer.com/collections/cidhfidfaf",
        "projects": []
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2026-07-20",
        "topic": "Genomics of Infectious Diseases",
        "website": "https://link.springer.com/collections/ffbaaggicb",
        "projects": ["https://github.com/mcphersonlab/ai-amr", 
                     "https://github.com/mcphersonlab/amr-clostridioides-difficile", 
                     "https://github.com/mcphersonlab/amr-staphylococcus-aureus"]
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2026-07-20",
        "topic": "Staphylococcal infections",
        "website": "https://link.springer.com/collections/fjheihhice",
        "projects": ["https://github.com/mcphersonlab/amr-staphylococcus-aureus", 
                     "https://github.com/mcphersonlab/tx-staph-bacteremia"]
    },
    {
        "journal": "BMC Genomics",
        "impact": "4.2",
        "due_date": "2026-07-24",
        "topic": "Genomics of human pathogens",
        "website": "https://link.springer.com/collections/iaeiigfdid",
        "projects": ["https://github.com/mcphersonlab/ai-amr", 
                     "https://github.com/mcphersonlab/amr-clostridioides-difficile"]
    },
    {
        "journal": "Genes & Nutrition",
        "impact": "4.6",
        "due_date": "2026-07-24",
        "topic": "Metabolomics, Metabolism, and Nutrition: Experimental Studies, Data Resources, and Computational Methods",
        "website": "https://link.springer.com/collections/bddbciigje",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-07-27",
        "topic": "Diagnosis and care of sepsis",
        "website": "https://www.nature.com/collections/fecjcifefd",
        "projects": ["https://github.com/mcphersonlab/tx-staph-bacteremia"]
    },
    {
        "journal": "BMC Urology",
        "impact": "2.3",
        "due_date": "2026-07-28",
        "topic": "Urinary tract infections: antibiotic resistance and management",
        "website": "https://link.springer.com/collections/igedifhjah",
        "projects": ["https://github.com/mcphersonlab/tx-uuti"]
    },
    {
        "journal": "npj Viruses",
        "impact": "N/A",
        "due_date": "2026-07-29",
        "topic": "Animal influenza virus epidemiology",
        "website": "https://www.nature.com/collections/ghahcecaba",
        "projects": []
    },
    {
        "journal": "npj Antimicrobials and Resistance",
        "impact": "8.7",
        "due_date": "2026-07-28",
        "topic": "Water Testing: Antimicrobial Resistance in Water",
        "website": "https://www.nature.com/collections/bjgbhdgcbf",
        "projects": ["https://github.com/mcphersonlab/amr-env-water"]
    },
    {
        "journal": "Nature Methods/Nature Structural & Molecular Biology",
        "impact": "28.8 / 15.8",
        "due_date": "2026-07-28",
        "topic": "Methods development in Cryo-ET and in situ structural determination",
        "website": "https://www.nature.com/ncomms/calls-for-papers",
        "projects": []
    },
    {
        "journal": "BMC Medical Research Methodology",
        "impact": "5.2",
        "due_date": "2026-07-30",
        "topic": "Causal inference and observational data vol. 2",
        "website": "https://link.springer.com/collections/hgihdahcfj",
        "projects": ["https://github.com/mcphersonlab/DOOR-STEP"]
    },
    {
        "journal": "Nature Immunology",
        "impact": "25.6",
        "due_date": "2026-07-30",
        "topic": "Host-Pathogen Interactions – Infection, Immunity and Beyond",
        "website": "https://www.nature.com/collections/jgggbjghji",
        "projects": ["https://github.com/mcphersonlab/mgx-immunol-regulatory-t-cells"]
    },
    {
        "journal": "npj Exercise Medicine and Health",
        "impact": "N/A",
        "due_date": "2026-07-30",
        "topic": "Physical Activity and Mental Health: From Mechanisms to Global Implementation",
        "website": "https://www.nature.com/collections/abiffchhca",
        "projects": []
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2026-07-31",
        "topic": "Bacteremia: advances in diagnosis, treatment, and management",
        "website": "https://www.biomedcentral.com/collections/col3461",
        "projects": ["https://github.com/mcphersonlab/tx-staph-bacteremia"]
    },
    {
        "journal": "npj Drug Discovery",
        "impact": "N/A",
        "due_date": "2026-07-31",
        "topic": "Pharmacokinetic-driven strategies in personalized drug discovery",
        "website": "https://www.nature.com/collections/fddbafafhg",
        "projects": []
    },
    {
        "journal": "Patterns",
        "impact": "8.1",
        "due_date": "2026-08-01",
        "topic": "Reanalysis",
        "website": "https://www.cell.com/patterns/special-issues/call-for-papers",
        "projects": []
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2026-08-02",
        "topic": "Infectious diseases of livestock",
        "website": "https://link.springer.com/collections/ehacghjgic",
        "projects": []
    },
    {
        "journal": "BMC Personalized Medicine",
        "impact": "N/A",
        "due_date": "2026-08-05",
        "topic": "Microbiome–drug interaction networks",
        "website": "https://link.springer.com/collections/idddeddhgf",
        "projects": []
    },
    {
        "journal": "Malaria Journal",
        "impact": "3.5",
        "due_date": "2026-08-11",
        "topic": "AI for Malaria Elimination: Data-Driven Innovations in Surveillance and Control",
        "website": "https://link.springer.com/collections/jiiggbechj",
        "projects": []
    },
    {
        "journal": "BMC Bioinformatics",
        "impact": "4.1",
        "due_date": "2026-08-14",
        "topic": "Predictive toxicology and chemical risk assessment",
        "website": "https://www.biomedcentral.com/collections/COL-3110",
        "projects": []
    },
    {
        "journal": "BMC Cancer",
        "impact": "4.7",
        "due_date": "2026-08-14",
        "topic": "Cancer control in low- and middle-income countries – Part II",
        "website": "https://link.springer.com/collections/bcefgdbfdf",
        "projects": []
    },
    {
        "journal": "BMC Anesthesiology",
        "impact": "3.5",
        "due_date": "2026-08-19",
        "topic": "Antimicrobial therapy in the intensive care unit",
        "website": "https://link.springer.com/collections/eibadehcci",
        "projects": ["https://github.com/mcphersonlab/tx-cap", 
                     "https://github.com/mcphersonlab/tx-staph-bacteremia"]
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2026-08-19",
        "topic": "Systematic reviews on infectious diseases - Part II",
        "website": "https://link.springer.com/collections/egjifidhdf",
        "projects": []
    },
    {
        "journal": "npj Viruses",
        "impact": "N/A",
        "due_date": "2026-08-21",
        "topic": "Phages in the environment",
        "website": "https://www.nature.com/collections/hcibigbcfe",
        "projects": []
    },
    {
        "journal": "Nature Communications/Communications Health/Communications Biology",
        "impact": "15.7",
        "due_date": "2026-08-28",
        "topic": "Infectious disease modelling for health policy",
        "website": "https://www.nature.com/collections/cafdeadabd/",
        "projects": ["https://github.com/mcphersonlab/ai-forecast-influenza"]
    },
    {
        "journal": "BMC Microbiology",
        "impact": "4.2",
        "due_date": "2026-08-28",
        "topic": "Antimicrobial Resistance",
        "website": "https://link.springer.com/collections/bdjebgejee",
        "projects": ["https://github.com/mcphersonlab/amr-clostridioides-difficile", 
                     "https://github.com/mcphersonlab/amr-staphylococcus-aureus", 
                     "https://github.com/mcphersonlab/amr-klebsiella-pneumoniae"]
    },
    {
        "journal": "ACS Infectious Diseases",
        "impact": "3.8",
        "due_date": "2026-09-01",
        "topic": "Emerging Tools for Infection Diagnosis, Prognosis, and Spread Control",
        "website": "https://axial.acs.org/medicinal-chemistry/call-for-papers-emerging-tools-for-infection-diagnosis-prognosis-and-spread-control",
        "projects": []
    },
    {
        "journal": "Patterns",
        "impact": "8.1",
        "due_date": "2026-09-01",
        "topic": "<a href='https://www.cell.com/patterns/special-issues/call-for-papers/medical-imaging' target='_blank' style='color: #007bff;'>Computational Imaging for Healthcare</a>",
        "website": "https://www.cell.com/patterns/special-issues/call-for-papers/medical-imaging",
        "projects": []
    },
    {
        "journal": "Nature Communications/Communications Biology/Communications Earth & Environment/Communications Medicine/Scientific Reports",
        "impact": "15.7",
        "due_date": "2026-09-22",
        "topic": "Evolutionary responses to contemporary global change",
        "website": "https://www.nature.com/collections/dhhejgghij",
        "projects": []
    },
    {
        "journal": "Nature Immunology/Nature Cell Biology",
        "impact": "25.6 / 28.0",
        "due_date": "2026-10-28",
        "topic": "<a href='https://www.nature.com/collections/jaehbihgeg' target='_blank' style='color: #007bff;'>Cell death and inflammatory signalling</a>",
        "website": "https://www.nature.com/collections/jaehbihgeg",
        "projects": []
    },
    {
        "journal": "Communications Earth & Environment/Nature Communications",
        "impact": "15.7",
        "due_date": "2026-10-28",
        "topic": "<a href='https://www.nature.com/collections/hjcbhageee/' target='_blank' style='color: #007bff;'>One Health 2026</a>",
        "website": "https://www.nature.com/collections/hjcbhageee/",
        "projects": []
    },
    {
        "journal": "BMC Artificial Intelligence",
        "impact": "4.6",
        "due_date": "2026-12-01",
        "topic": "AI for clinical trial optimization",
        "website": "https://link.springer.com/collections/ahddfdfifi",
        "projects": []
    },
    {
        "journal": "BMC Medical Informatics and Decision Making",
        "impact": "3.5",
        "due_date": "2026-12-01",
        "topic": "Decision tools to manage and prevent antimicrobial resistance and healthcare-associated infections",
        "website": "https://link.springer.com/collections/jjejdiccch",
        "projects": ["https://github.com/mcphersonlab/ai-amr"]
    },
    {
        "journal": "Philosophy & Technology",
        "impact": "5.1",
        "due_date": "2026-12-01",
        "topic": "The ethics of medical artificial intelligence: Trust and adoption of AI in healthcare",
        "website": "https://link.springer.com/collections/abfhhheefd",
        "projects": []
    },
    {
        "journal": "Nature Neuroscience",
        "impact": "25.0",
        "due_date": "2026-12-05",
        "topic": "<a href='https://www.nature.com/collections/bchejjbhae' target='_blank' style='color: #007bff;'>The Gut-Brain Axis and Health</a>",
        "website": "https://www.nature.com/collections/bchejjbhae",
        "projects": []
    },
    {
        "journal": "Nature Medicine/Nature Metabolism",
        "impact": "87.3",
        "due_date": "2026-12-06",
        "topic": "<a href='https://www.nature.com/collections/hidgieebfe/' target='_blank' style='color: #007bff;'>Microbiome and Energy Metabolism</a>",
        "website": "https://www.nature.com/collections/hidgieebfe/",
        "projects": []
    },
    {
        "journal": "International Journal of STEM Education",
        "impact": "4.6",
        "due_date": "2027-01-31",
        "topic": "AI Literacy and STEM Education",
        "website": "https://link.springer.com/collections/chdfcibfje",
        "projects": []
    },
    {
        "journal": "CID",
        "impact": "7.3",
        "due_date": "Ongoing",
        "topic": "Infection Complications of hurricanes, floods, and weather issues",
        "website": "https://academic.oup.com/idsa/pages/calls-for-papers",
        "projects": ["https://github.com/mcphersonlab/StormPath"]
    },
    {
        "journal": "JID",
        "impact": "5.8",
        "due_date": "Ongoing",
        "topic": "Moving the microbiome from the bench to the bedside",
        "website": "https://academic.oup.com/idsa/pages/calls-for-papers",
        "projects": ["https://github.com/mcphersonlab/MicrobiomeHUES"]
    },
    {
        "journal": "mBio",
        "impact": "4.7",
        "due_date": "Ongoing",
        "topic": "Clinical microbiology",
        "website": "https://journals.asm.org/asm-calls-for-papers",
        "projects": ["https://github.com/mcphersonlab/amr-clostridioides-difficile", 
                     "https://github.com/mcphersonlab/amr-staphylococcus-aureus"]
    },
    {
        "journal": "Seminars in Immunopathology",
        "impact": "N/A",
        "due_date": "Ongoing",
        "topic": "Global Pandemics",
        "website": "https://link.springer.com/collections/feabcghdfa",
        "projects": []
    },
    {
        "journal": "Nature Medicine/Nature Metabolism",
        "impact": "87.3",
        "due_date": "2026-04-24",
        "topic": "Obesity",
        "website": "https://www.nature.com/collections/aaadhbgfbg/",
        "projects": []
    },
    {
        "journal": "Nature Cell Biology",
        "impact": "28.0",
        "due_date": "2026-11-30",
        "topic": "Signalling Pathways of Innate Immunity",
        "website": "https://www.nature.com/collections/ihibjjdcee",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-06-30",
        "topic": "Phages: from biology to the clinic",
        "website": "https://www.nature.com/collections/ddgicfcaee",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-06-09",
        "topic": "Repetitive elements in health and disease",
        "website": "https://www.nature.com/collections/bfidjigcbc",
        "projects": []
    },
    {
        "journal": "Nature Cities",
        "impact": "N/A",
        "due_date": "2026-07-31",
        "topic": "Urban air quality",
        "website": "https://www.nature.com/collections/bjbghhgfjh",
        "projects": []
    },
    {
        "journal": "npj Exercise Medicine and Health",
        "impact": "N/A",
        "due_date": "2026-09-03",
        "topic": "Exercise and Physical Activity in Health and Disease",
        "website": "https://www.nature.com/collections/ggcficdbdg/",
        "projects": []
    },
    {
        "journal": "npj Emerging Contaminants",
        "impact": "N/A",
        "due_date": "2026-10-31",
        "topic": "Antimicrobial Drugs and Antimicrobial Resistance in the Environment",
        "website": "https://www.nature.com/collections/cfjjbefghj",
        "projects": []
    },
    {
        "journal": "Nature Genetics",
        "impact": "29.0",
        "due_date": "2026-11-30",
        "topic": "Mechanisms and impact of 3D genome organisation",
        "website": "https://www.nature.com/collections/bacjiafbeh",
        "projects": []
    },
    {
        "journal": "Nature Communications/Nature Medicine/Communications Medicine/Communications Health/npj Digital Medicine",
        "impact": "87.3",
        "due_date": "2027-02-12",
        "topic": "Digital Medicine for Infectious Diseases",
        "website": "https://www.nature.com/collections/ddhbhbfgid",
        "projects": []
    },
    {
        "journal": "npj Systems Biology and Applications",
        "impact": "N/A",
        "due_date": "2026-09-12",
        "topic": "Systems immunology: multi-omics approaches, dynamical modeling and novel agentic AI approaches",
        "website": "https://www.nature.com/collections/heaibjjajc",
        "projects": []
    },
    {
        "journal": "Nature Immunology",
        "impact": "25.6",
        "due_date": "2026-11-02",
        "topic": "Crosstalk Between Tissue-Resident Adaptive and Innate Memory Cells",
        "website": "https://www.nature.com/collections/ccbcciachj",
        "projects": []
    },
    {
        "journal": "npj Gut and Liver",
        "impact": "N/A",
        "due_date": "2026-05-14",
        "topic": "The immune cells landscape in the gut-liver axis",
        "website": "https://www.nature.com/collections/jjjihaaiee",
        "projects": []
    },
    {
        "journal": "npj Autoimmunity",
        "impact": "N/A",
        "due_date": "2026-08-17",
        "topic": "Environmental Triggers and Autoimmune Diseases",
        "website": "https://www.nature.com/collections/icjbgiabeh",
        "projects": []
    },
    {
        "journal": "npj Aging",
        "impact": "N/A",
        "due_date": "2026-04-29",
        "topic": "Immuno-senescence",
        "website": "https://www.nature.com/collections/jgafgefgic",
        "projects": []
    },
    {
        "journal": "npj Toxicology",
        "impact": "N/A",
        "due_date": "2026-11-25",
        "topic": "Pollutants and Toxicology: Gut Microbiota Dysbiosis as a Critical Biomarker",
        "website": "https://www.nature.com/collections/cejcagffbf",
        "projects": []
    },
    {
        "journal": "Nature Structural and Molecular Biology",
        "impact": "15.8",
        "due_date": "2026-10-31",
        "topic": "DNA repair and human disease",
        "website": "https://www.nature.com/collections/ehffcdddfb/",
        "projects": []
    },
    {
        "journal": "Humanities and Social Sciences Communications",
        "impact": "3.9",
        "due_date": "2026-11-24",
        "topic": "Pharmaceutical intellectual property",
        "website": "https://www.nature.com/collections/bffjbiagge",
        "projects": []
    },
    {
        "journal": "Humanities and Social Sciences Communications",
        "impact": "3.9",
        "due_date": "2026-08-05",
        "topic": "Research futures: opportunities, challenges, and competitiveness of doctoral and early-career researchers",
        "website": "https://www.nature.com/collections/jjbecghcag",
        "projects": []
    },
    {
        "journal": "Scientific Data",
        "impact": "4.0",
        "due_date": "2026-07-08",
        "topic": "Transcriptomics data from clinical isolates",
        "website": "https://www.nature.com/collections/aagedjdhjf",
        "projects": []
    },
    {
        "journal": "npj Drug Discovery",
        "impact": "N/A",
        "due_date": "2026-06-30",
        "topic": "Medicinal Chemistry Approaches for Small-Molecule Drug Discovery",
        "website": "https://www.nature.com/collections/icgbagijjd",
        "projects": []
    },
    {
        "journal": "npj Artificial Intelligence",
        "impact": "N/A",
        "due_date": "2026-07-10",
        "topic": "AI in Chemistry",
        "website": "https://www.nature.com/collections/gcbedibjhc",
        "projects": []
    },
    {
        "journal": "npj Climate and Atmospheric Science",
        "impact": "N/A",
        "due_date": "2026-10-31",
        "topic": "AI-Driven Innovation in Atmospheric Chemistry and Composition–Climate Interactions",
        "website": "https://www.nature.com/collections/ggejajfbei",
        "projects": []
    },
    {
        "journal": "npj Cardiovascular Health",
        "impact": "N/A",
        "due_date": "2026-03-25",
        "topic": "In pursuit of novel drug targets for cardiovascular disease",
        "website": "https://www.nature.com/collections/ciacchcidh",
        "projects": []
    },
    {
        "journal": "Scientific Data",
        "impact": "4.0",
        "due_date": "2027-03-12",
        "topic": "Bacteria, archaea and virus genomics",
        "website": "https://www.nature.com/collections/ejchgjiajh",
        "projects": []
    },
    {
        "journal": "npj Exercise Medicine and Health",
        "impact": "N/A",
        "due_date": "2026-11-25",
        "topic": "Nutritional strategies to optimise the health outcomes of physical activity and exercise interventions",
        "website": "https://www.nature.com/collections/gjhabgbcha",
        "projects": []
    },
    {
        "journal": "Experimental & Molecular Medicine",
        "impact": "N/A",
        "due_date": "2026-12-02",
        "topic": "Single-cell omics: from technology to biology (Reviews)",
        "website": "https://www.nature.com/collections/gffeedjjjb",
        "projects": []
    },
    {
        "journal": "npj Viruses",
        "impact": "N/A",
        "due_date": "2026-07-31",
        "topic": "Virome",
        "website": "https://www.nature.com/collections/ggifegcdbj",
        "projects": []
    },
    {
        "journal": "npj Viruses",
        "impact": "N/A",
        "due_date": "2026-08-21",
        "topic": "Phages as antimicrobial therapy",
        "website": "https://www.nature.com/collections/achdiaidjj",
        "projects": []
    },
    {
        "journal": "npj Viruses",
        "impact": "N/A",
        "due_date": "2026-03-20",
        "topic": "Antiviral Therapy",
        "website": "https://www.nature.com/collections/jihcibajea",
        "projects": []
    },
    {
        "journal": "npj Fungal Science",
        "impact": "N/A",
        "due_date": "2026-09-22",
        "topic": "Emerging Fungal Pathogens",
        "website": "https://www.nature.com/collections/hdiadchghc",
        "projects": []
    },
    {
        "journal": "Nature Water",
        "impact": "24.1",
        "due_date": "2026-06-30",
        "topic": "Tropical cyclones impacts and preparedness",
        "website": "https://www.nature.com/collections/beigiaacce",
        "projects": []
    },
    {
        "journal": "Nature Human Behaviour",
        "impact": "N/A",
        "due_date": "2026-11-27",
        "topic": "Basic Psychological Needs and Well-Being",
        "website": "https://www.nature.com/collections/diihddgjcg",
        "projects": []
    },
    {
        "journal": "Value in Health Regional Issues",
        "impact": "N/A",
        "due_date": "2026-04-30",
        "topic": "Economics of Antimicrobial Resistance: Costs, Consequences, and Policy Responses",
        "website": "https://www.ispor.org/publications/journals/value-in-health-regional-issues/for-authors/call-for-papers",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-11-25",
        "topic": "Viral infections and the nervous system",
        "website": "https://www.nature.com/collections/jedibijbag",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-12-10",
        "topic": "Soft materials for drug delivery",
        "website": "https://www.nature.com/collections/hfdadgcdii",
        "projects": []
    },
    {
        "journal": "Communications AI & Computing",
        "impact": "N/A",
        "due_date": "2026-12-13",
        "topic": "Agentic AI Systems",
        "website": "https://www.nature.com/collections/gaejiiicah",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-12-21",
        "topic": "Organoid models for infectious diseases",
        "website": "https://www.nature.com/collections/hdbicfdbeg",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2026-12-25",
        "topic": "Interpretable models for spatial transcriptomics",
        "website": "https://www.nature.com/collections/iicebchbih/",
        "projects": []
    },
    {
        "journal": "Nature Biomedical Engineering",
        "impact": "N/A",
        "due_date": "2026-12-30",
        "topic": "Microphysiological systems for advanced modeling, high-throughput evaluation, and clinical translation",
        "website": "https://www.nature.com/collections/fgjeddegjc",
        "projects": []
    },
    {
        "journal": "Communications AI & Computing",
        "impact": "N/A",
        "due_date": "2026-12-31",
        "topic": "Quantum machine learning: understanding capabilities, limitations, and perspectives for quantum advantage",
        "website": "https://www.nature.com/collections/iheeaggidj",
        "projects": []
    },
    {
        "journal": "Communications Health",
        "impact": "N/A",
        "due_date": "2027-03-31",
        "topic": "Bridging environmental microbes to human, animal and planetary health",
        "website": "https://www.nature.com/collections/hjahhiejef",
        "projects": []
    },
    {
        "journal": "Communications Health",
        "impact": "N/A",
        "due_date": "2027-01-08",
        "topic": "Implementation Science in Public Health",
        "website": "https://www.nature.com/collections/ebgdeifaei",
        "projects": []
    },
    {
        "journal": "Nature Portfolio",
        "impact": "N/A",
        "due_date": "2027-01-23",
        "topic": "The expanding therapeutic landscape of GLP-1 receptor agonists",
        "website": "https://www.nature.com/collections/hcgegcgcgh",
        "projects": []
    },
    {
        "journal": "Communications Earth & Environment",
        "impact": "N/A",
        "due_date": "2027-01-28",
        "topic": "Functional Soil Ecology",
        "website": "https://www.nature.com/collections/hbhaegbjgi/",
        "projects": []
    },
    {
        "journal": "Nature Structural & Molecular Biology",
        "impact": "15.8",
        "due_date": "2027-01-28",
        "topic": "Peptide drug design",
        "website": "https://www.nature.com/collections/iaafbfhcch",
        "projects": []
    },
    {
        "journal": "Communications Earth & Environment",
        "impact": "N/A",
        "due_date": "2027-02-07",
        "topic": "High-resolution modeling for Earth system",
        "website": "https://www.nature.com/collections/cjeacddcbc",
        "projects": []
    },
    {
        "journal": "Nature Medicine",
        "impact": "87.3",
        "due_date": "2027-02-18",
        "topic": "Clinical Research in Respiratory Medicine",
        "website": "https://www.nature.com/collections/bdaadggjeb",
        "projects": []
    },
    {
        "journal": "Nature Chemical Biology",
        "impact": "N/A",
        "due_date": "2027-02-25",
        "topic": "Protein Dynamics Informing Structure, Function, and Evolution",
        "website": "https://www.nature.com/collections/bhjjedadcb",
        "projects": []
    },
    {
        "journal": "Nature Communications",
        "impact": "15.7",
        "due_date": "2027-02-27",
        "topic": "Translational challenges in multi drug discovery: model informed design to enhance efficacy and limit resistance",
        "website": "https://www.nature.com/collections/gbhjbiacji",
        "projects": []
    },
    {
        "journal": "Nature Genetics",
        "impact": "29.0",
        "due_date": "2027-02-28",
        "topic": "Human Admixture and Migration",
        "website": "https://www.nature.com/collections/bidgeabjaa",
        "projects": []
    },
    {
        "journal": "Nature Immunology",
        "impact": "25.6",
        "due_date": "2027-03-01",
        "topic": "Inflammation, Immunometabolism, and Chronic Disease",
        "website": "https://www.nature.com/collections/dccecdcjjh/",
        "projects": []
    },
    {
        "journal": "JAMA",
        "impact": "N/A",
        "due_date": "2027-09-30",
        "topic": "Artificial Intelligence Across the JAMA Network",
        "website": "https://doi.org/10.1001/jama.2025.15074",
        "projects": []
    },
    {
        "journal": "Cell Reports Medicine",
        "impact": "N/A",
        "due_date": "Ongoing",
        "topic": "Bench-to-Bedside Initiative",
        "website": "https://www.cell.com/cp/special-issues/call-for-papers/bench-to-bedside-initiative",
        "projects": []
    },
    {
        "journal": "npj Antimicrobials and Resistance/npj Biofilms and Microbiomes/Scientific Reports",
        "impact": "9.3",
        "due_date": "2027-04-01",
        "topic": "AMR and microbiome",
        "website": "https://www.nature.com/collections/eaiahagigj",
        "projects": [
            "https://github.com/mcphersonlab/amr-env-food",
            "https://github.com/mcphersonlab/amr-env-water",
            "https://github.com/mcphersonlab/amr-klebsiella-pneumoniae",
            "https://github.com/mcphersonlab/amr-enterococcus-faecium",
            "https://github.com/mcphersonlab/amr-acinetobacter-baumannii",
            "https://github.com/mcphersonlab/amr-clostridioides-difficile",
            "https://github.com/mcphersonlab/mgx-cdi-vre",
            "https://github.com/mcphersonlab/MicroSCOPE"
        ]
    },
    {
        "journal": "npj Antimicrobials and Resistance",
        "impact": "8.7",
        "due_date": "2027-08-20",
        "topic": "AMR genomic surveillance and epidemiology in LMICs",
        "website": "https://www.nature.com/collections/dgghhacede",
        "projects": ["https://github.com/mcphersonlab/amr-staphylococcus-aureus"]
    },
    {
        "journal": "npj Viruses",
        "impact": "N/A",
        "due_date": "2027-09-02",
        "topic": "Artificial intelligence in virology",
        "website": "https://www.nature.com/collections/acgaehfjff",
        "projects": [
            "https://github.com/mcphersonlab/ai-forecast-influenza",
            "https://github.com/mcphersonlab/mgx-virome",
            "https://github.com/mcphersonlab/epi-hbv",
            "https://github.com/mcphersonlab/pcol-vcddmde-hbv",
            "https://github.com/mcphersonlab/phys-hiv-lenacapavir"
        ]
    },
    {
        "journal": "npj Digital Medicine",
        "impact": "15.1",
        "due_date": "2027-04-30",
        "topic": "Computational drug repurposing in the era of multimodal data and artificial intelligence",
        "website": "https://www.nature.com/collections/faheahbdeg",
        "projects": [
            "https://github.com/mcphersonlab/ai-amr",
            "https://github.com/mcphersonlab/ai-forecast-pharmacology",
            "https://github.com/mcphersonlab/structure-function-pharmacology",
            "https://github.com/mcphersonlab/SpaceTime"
        ]
    },
    {
        "journal": "Nutrition & Diabetes",
        "impact": "N/A",
        "due_date": "2027-07-31",
        "topic": "The gut microbiome",
        "website": "https://www.nature.com/collections/ejeefajafh",
        "projects": [
            "https://github.com/mcphersonlab/mgx-mbx-glp-1",
            "https://github.com/mcphersonlab/mgx-mbx-abx-cdi",
            "https://github.com/mcphersonlab/mgx-mbx-colorectal-cancer"
        ]
    },
    {
        "journal": "Genome Biology",
        "impact": "9.4",
        "due_date": "2027-06-30",
        "topic": "Interpretable AI for genomic discovery",
        "website": "https://link.springer.com/collections/jccaeiagjf",
        "projects": ["https://github.com/mcphersonlab/namd-adk"]
    },
    {
        "journal": "BMC Artificial Intelligence",
        "impact": "4.6",
        "due_date": "2027-07-14",
        "topic": "Microbiome complexity unlocked by computational intelligence",
        "website": "https://link.springer.com/collections/jhefedbcff",
        "projects": [
            "https://github.com/mcphersonlab/MicrobiomeHUES",
            "https://github.com/mcphersonlab/clostridioides_atlas",
            "https://github.com/mcphersonlab/env-mgx-pd"
        ]
    },
    {
        "journal": "BMC Pharmacology and Toxicology",
        "impact": "N/A",
        "due_date": "2027-06-22",
        "topic": "AI and machine learning for drug discovery",
        "website": "https://link.springer.com/collections/daeecagfej",
        "projects": ["https://github.com/mcphersonlab/pharm-comm-ai"]
    },
    {
        "journal": "BMC Infectious Diseases",
        "impact": "3.1",
        "due_date": "2027-06-30",
        "topic": "Combatting AMR in infectious disease management",
        "website": "https://link.springer.com/collections/cejfecjbbg",
        "projects": [
            "https://github.com/mcphersonlab/amr-candida-auris",
            "https://github.com/mcphersonlab/amr-aspergillus-fumigatus",
            "https://github.com/mcphersonlab/amr-lomentospora-prolificans",
            "https://github.com/mcphersonlab/amr-mycobacterium-tuberculosis"
        ]
    },
    {
        "journal": "Future Journal of Pharmaceutical Sciences",
        "impact": "N/A",
        "due_date": "2027-04-06",
        "topic": "Antimicrobial resistance: challenges and new therapeutic approaches",
        "website": "https://link.springer.com/collections/bcafaaibfe",
        "projects": ["https://github.com/mcphersonlab/amr-neisseria-gonorrhoeae"]
    },
    {
        "journal": "Journal of Medicinal Chemistry",
        "impact": "6.8",
        "due_date": "2027-04-30",
        "topic": "Advances and challenges in DMPK in drug discovery",
        "website": "https://axial.acs.org/medicinal-chemistry/call-for-papers-advances-and-challenges-in-dmpk-in-drug-discovery",
        "projects": ["https://github.com/mcphersonlab/ai-forecast-pharmacology"]
    },
    {
        "journal": "Infection and Immunity",
        "impact": "3.1",
        "due_date": "2027-03-31",
        "topic": "Bacterial antagonism and microbial competition",
        "website": "https://journals.asm.org/journal/iai/bacterial-antagonism",
        "projects": [
            "https://github.com/mcphersonlab/mgx-clostridioides-difficile",
            "https://github.com/mcphersonlab/mgx-immunol-regulatory-t-cells",
            "https://github.com/mcphersonlab/mgx-abx-healthy"
        ]
    },
    {
        "journal": "Evolution, Medicine, and Public Health",
        "impact": "N/A",
        "due_date": "2027-01-31",
        "topic": "Microbial evolution: impacts on human health",
        "website": "https://academic.oup.com/emph/pages/microbial-evolution",
        "projects": [
            "https://github.com/mcphersonlab/EarthEpi",
            "https://github.com/mcphersonlab/StormPath",
            "https://github.com/mcphersonlab/amr-hiv"
        ]
    },
    {
        "journal": "Frontiers in Microbiology",
        "impact": "5.8",
        "due_date": "2027-03-28",
        "topic": "Computational and AI-enabled targeting of microbial antimicrobial resistance and virulence",
        "website": "https://www.frontiersin.org/research-topics/83645/computational-and-ai-enabled-targeting-of-microbial-antimicrobial-resistance-and-virulence",
        "projects": [
            "https://github.com/mcphersonlab/amr-pseudomonas-aeruginosa",
            "https://github.com/mcphersonlab/pcol-biofilm-rifamycins"
        ]
    }
]


# Captures project_name, project_url, journal, website, and deadline_text
# from each row in the Current Active Projects markdown table.
_PROJECT_ROW_PATTERN = re.compile(
    r"^\| \[([^\]]+)\]\((https://github\.com/[^)]+)\) \| "
    r"[^|\n]* \| \*\*\[([^\]]+)\]\(([^)]+)\)\*\*<br><em>Deadline: ([^<]+)</em> "
    r"\| [^|\n]* \|$",
    re.MULTILINE,
)

SPECIAL_CALL_DUE_DATE_RULES = {
    "TBD": {
        "sort_date": datetime(9999, 12, 30),
        "display_date": "TBD",
    },
    "Ongoing": {
        "sort_date": datetime(9999, 12, 31),
        "display_date": "Ongoing",
    },
}

SPECIAL_CALL_DUE_DATES = set(SPECIAL_CALL_DUE_DATE_RULES)

_JOURNAL_ALIASES = {
    "cid": {"cid", "clinical infectious diseases"},
    "clinical infectious diseases": {"cid", "clinical infectious diseases"},
    "jid": {"jid", "journal of infectious diseases"},
    "journal of infectious diseases": {"jid", "journal of infectious diseases"},
}


def _normalize_deadline(deadline_text, source_path, entry_label):
    if deadline_text in SPECIAL_CALL_DUE_DATES:
        return deadline_text
    try:
        return datetime.strptime(deadline_text, "%B %d, %Y").strftime("%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(
            f"Unsupported call-for-papers deadline {deadline_text!r} for {entry_label} in {source_path}"
        ) from exc


def _journal_matches(left, right):
    left_key = left.strip().lower()
    right_key = right.strip().lower()
    left_aliases = _JOURNAL_ALIASES.get(left_key, {left_key})
    right_aliases = _JOURNAL_ALIASES.get(right_key, {right_key})
    return right_key in left_aliases or left_key in right_aliases


def _paper_matches_expected(paper, expected):
    return (
        _journal_matches(paper["journal"], expected["journal"])
        and paper["website"] == expected["website"]
        and paper["due_date"] == expected["due_date"]
    )


def _extract_active_project_calls():
    projects_path = Path(__file__).parent / "projects" / "index.qmd"
    project_calls = []
    try:
        projects_text = projects_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise OSError(f"Unable to load active project calls from {projects_path}") from exc

    for match in _PROJECT_ROW_PATTERN.finditer(projects_text):
        project_name, project_url, journal, website, deadline_text = match.groups()
        project_calls.append(
            {
                "project_name": project_name.strip(),
                "project_url": project_url.strip(),
                "question": "",
                "journal": journal.strip(),
                "website": website.strip(),
                "due_date": _normalize_deadline(deadline_text.strip(), projects_path, project_name.strip()),
            }
        )

    if not project_calls:
        raise ValueError(
            f"No active project call rows were detected in {projects_path}; "
            "update the Current Active Projects table format or the active-project row regex in "
            "research/_callforpapers_data.py."
        )

    return project_calls


def _sync_active_project_calls(papers_data):
    active_project_calls = _extract_active_project_calls()
    if not active_project_calls:
        return papers_data

    synced_papers = [dict(paper) for paper in papers_data]
    configured_project_urls = {
        project_url.strip()
        for paper in synced_papers
        for project_url in (paper.get("projects") or [])
        if isinstance(project_url, str) and project_url.strip()
    }

    # Reuse known journal impact factors when a new row must be appended from
    # projects.qmd so we do not regress to N/A for journals already tracked here.
    known_journal_impacts = {}
    for paper in synced_papers:
        impact_value = (paper.get("impact") or "").strip()
        if impact_value and impact_value != "N/A" and re.search(r"\d", impact_value):
            known_journal_impacts.setdefault(paper.get("journal", "").strip(), impact_value)

    grouped_calls = {}
    for item in active_project_calls:
        key = (item["journal"], item["website"], item["due_date"])
        grouped_calls.setdefault(key, []).append(item)

    for (journal, website, due_date), items in grouped_calls.items():
        matching_entry = next(
            (
                paper
                for paper in synced_papers
                if _paper_matches_expected(
                    paper,
                    {"journal": journal, "website": website, "due_date": due_date},
                )
            ),
            None,
        )

        items = [
            item
            for item in items
            if item["project_url"] not in configured_project_urls
            and (matching_entry is None or not matching_entry.get("projects"))
        ]
        if not items:
            continue

        project_urls = []
        topic_parts = []
        for item in items:
            if item["project_url"] not in project_urls:
                project_urls.append(item["project_url"])
            if item["question"] and item["question"] not in topic_parts:
                topic_parts.append(item["question"])

        if matching_entry:
            for project_url in project_urls:
                if project_url not in matching_entry["projects"]:
                    matching_entry["projects"].append(project_url)
            continue

        synced_papers.append(
            {
                "journal": journal,
                "impact": known_journal_impacts.get(journal, "N/A"),
                "due_date": due_date,
                "topic": " / ".join(topic_parts),
                "website": website,
                "projects": project_urls,
            }
        )

    return synced_papers


call_for_papers = _sync_active_project_calls(call_for_papers)

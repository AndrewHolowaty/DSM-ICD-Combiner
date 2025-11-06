# -*- coding: utf-8 -*-
"""
DSM/ICD Differential Diagnosis — CLI Test Only
Compatible with Python 3.
"""

import random

def generate_differential(dsm_codes, icd_codes):
    sample_conditions = [
        "Major Depressive Disorder",
        "Generalized Anxiety Disorder",
        "Post-Traumatic Stress Disorder",
        "Bipolar II Disorder",
        "Adjustment Disorder",
        "Obsessive-Compulsive Personality Traits",
        "Avoidant Personality Disorder",
        "Substance-Induced Mood Disorder"
    ]
    combined = dsm_codes + icd_codes
    random.shuffle(sample_conditions)
    diagnosis = sample_conditions[:3]
    return "Input Codes: {}\n\nPossible Differential:\n- {}".format(
        ", ".join(combined), "\n- ".join(diagnosis)
    )

def main():
    dsm_input = input("Enter DSM codes (comma-separated): ").strip()
    icd_input = input("Enter ICD codes (comma-separated): ").strip()
    dsm_codes = [x.strip() for x in dsm_input.split(",") if x.strip()]
    icd_codes = [x.strip() for x in icd_input.split(",") if x.strip()]

    if not dsm_codes and not icd_codes:
        print("Please enter at least one DSM or ICD code.")
        return

    result = generate_differential(dsm_codes, icd_codes)
    print("\n" + result)

if __name__ == "__main__":
    main()
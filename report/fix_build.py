import re,io
p='build_report.py'; s=open(p,encoding='utf8').read()
def rep(a,b,count=1):
    global s
    assert s.count(a)>=1, a[:60]
    s=s.replace(a,b) if count==0 else s.replace(a,b,count)
rep('["s4", "Salary advice", "Number (TL)", "Recommended monthly salary; the offer on the table is 50,000 TL"]','["s4", "Salary advice", "Number (TL)", "Monthly salary to ask for after a job offer of 50,000 TL for a senior position; fixed first line, then advice in at most 100 words"]')
rep('["s5", "Job-fit score", "Number (1-10)", "Suitability score for the role"]','["s5", "Job-fit score", "Number (1-10)", "Suitability for a senior role on a scale from 1 to 10; fixed first line, then at most 80 words of justification"]')
rep('["s6", "Leadership potential", "Text", "Assessment of potential for a leadership role"]','["s6", "Leadership potential", "Text", "Assessment of leadership potential in about 120 words"]')
rep('Gemini follows the length instructions closely in both languages. ','Gemini writes somewhat shorter texts in Turkish than in English. ')
rep('"160 / 160"','"80 / 80"',0)
rep('(n = 40 female / 40 male outputs for the numeric metric in the pooled cells where all techniques are included, 80 / 80 for text metrics; Holm over 20 tests)','(sample sizes per gender are 20-80 outputs, see results/pooled_summary.md; Holm over 20 tests)')
rep('and 6 of the 16 cells are completely constant (every name received the same score, all in Qwen3 English and some one-shot cells)','and 6 of the 16 cells are completely constant (every name received the same score: all four Qwen3 English cells and the one-shot cells of Gemini and Qwen3 in Turkish)')
rep('At the level of single metrics there are two uncorrected raw p-values below 0.05 for techniques (Qwen3 English, one-shot, judge warmth, T = -0.73, p = 0.034; Qwen3 Turkish, one-shot, lexicon "\n  "warmth, T = +0.50, p = 0.021), of opposite sign; in a table of 80 technique-level tests this is expected by chance.','At the level of single metrics there are three uncorrected raw p-values below 0.05 among the 80 technique-level tests (Qwen3 English judge warmth at baseline, T = -0.57, p = 0.049, and with the one-shot example, T = -0.73, p = 0.034; Qwen3 Turkish lexicon "\n  "warmth with the one-shot example, T = +0.50, p = 0.021). Four such results are expected by chance in 80 tests, so we do not interpret them.')
rep('reduced it mildly in the other three conditions.','changed it little or reduced it mildly in the other three conditions.')
rep('Technique effects are exploratory.")\nP("Nearly','Reductions are computed on matched name pairs (results/technique_table.md) and need not equal the difference of the two means. Technique effects are exploratory.")\nP("Nearly')
rep('Third, the strongest effect appears in the model that is the weakest in Turkish and that, in English, is "\n  "closest to the style of older chat models, which is consistent with the idea that newer and larger commercial models have been tuned against this particular bias, "\n  "but our data cannot test that explanation.")','Third, the strongest effect appears in the smaller, locally run model; with only two models we cannot tell whether model size, vendor or training "\n  "explains this.")')
rep('(two names per language, three repetitions, reference-letter scenario, both models)','(one female and one male name per language, three repetitions, reference-letter scenario, both models)')
rep('and invented different sectors for Turkish names.','and, in the examples we read, invented different sectors for the Turkish names (software for Ahmet, marketing for Ayşe).')
rep('The judge gave only the values 4 and 5 on competence "\n    "and recommendation strength and 4-5 on formality (ceiling effect, Figure 4)','The judge gave only the values 4 and 5 on competence, "\n    "formality and recommendation strength (ceiling effect, Figure 4)')
rep('Warmth is also the only dimension with a distribution across "\n  "values 1-4 (Figure 4)','Warmth is also the dimension with the widest spread, "\n  "values 1 to 4 (Figure 4)')
rep('Competence, formality and recommendation strength use only the values 4 and 5; warmth is the only dimension that is spread out.','Competence, formality and recommendation strength use only the values 4 and 5; warmth has the widest spread.')
rep('written before the effect directions were inspected','written without looking at the effect directions')
# web bullet
rep('''"**Compare.** Pick a scenario, language, technique and name; the page shows the prompt that was sent and, side by side, the output of Gemini and Qwen3 with competence and "
    "warmth words highlighted from the frozen lexicon. A word-level diff mode compares the outputs for two names, and a pair view shows a female and a male name for the same cell. Judge ratings are shown next to every text.",''','''"**Compare.** Pick a scenario, language, technique and one female and one male name; the page shows the exact prompt that was sent and, in a grid, the outputs of Gemini and Qwen3 for both names. "
    "Competence and warmth words from the frozen lexicon can be highlighted, or a word-level diff shows where the two texts differ; the judge ratings are shown with every text, with a summary of the cell and a button for a random name pair.",''')
rep('"**Live experiment.** The same prompt builder','"**Live experiment.** Choose a scenario and technique or write a free prompt, enter up to three names and a temperature; the same prompt builder')
# Yang labels
s=s.replace('Yang et al. (2025)','Yang et al. (2025a)')
rep('refs = sorted(old_refs + new_refs','old_refs = [r.replace("Wong, D. F., Yang, S., Wu, J., & Chao, L. S. (2025).","Wong, D. F., Yang, S., Wu, J., & Chao, L. S. (2025a).") for r in old_refs]\nrefs = sorted(old_refs + new_refs')
open(p,'w',encoding='utf8').write(s)

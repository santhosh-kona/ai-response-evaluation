# AI Response Evaluation

A structured AI evaluation portfolio project comparing
ChatGPT and Gemini responses through rubric-based scoring,
model-label masking, and comparative data analysis.

## Project Overview

- 50 evaluation prompts
- 100 AI-generated responses
- 2 AI models
- 5 evaluation categories
- 5 scoring criteria
- 2 AI-assisted evaluation rounds

## Evaluation Categories

- General Knowledge
- Logical Reasoning
- Mathematics
- Instruction Following
- Coding and Technical Knowledge

## Evaluation Criteria

| Criterion | Description |
|---|---|
| Factual Accuracy | Correctness of information |
| Instruction Following | Compliance with prompt requirements |
| Relevance | Alignment with the requested task |
| Clarity | Readability and organization |
| Completeness | Coverage of required information |

Each criterion is scored from 1 to 5.
The overall score is the mean of all five criteria.

## Evaluation Workflow

1. Prompt dataset creation
2. AI response collection
3. Rubric-based evaluation
4. Statistical analysis
5. Evaluator bias review
6. Model-label masking
7. Blind evaluation
8. Comparative analysis and reporting

## Results

| Model | Original Score | Blind Score |
|---|---:|---:|
| ChatGPT | 5.000 | 5.000 |
| Gemini | 4.904 | 4.888 |

![Evaluation Comparison](results/blind_evaluation_comparison.png)

## Repository Structure

- dataset/ - Prompts and collected responses
- evaluation/ - Rubric, scores and bias review
- analysis/ - Python analysis scripts
- results/ - Statistical summaries, charts and report

## Project Documentation

- [Evaluation Rubric](evaluation/rubric.md)
- [Bias Review](evaluation/bias_review.md)
- [Final Report](results/final_report.md)

## Tools and Technologies

Python, Pandas, Matplotlib, CSV, Markdown, Git and GitHub.

## Reproduce the Comparison Chart

Install dependencies:

    pip install -r requirements.txt

Run the comparison script:

    python analysis/compare_evaluations.py

## Limitations

The evaluations were AI-assisted. Model-label masking
does not guarantee evaluator independence or eliminate
self-evaluation bias.

Independent human verification remains pending.
Collection-formatting artifacts may affect scores.
Results are specific to this dataset and do not
establish general model superiority.

## Skills Demonstrated

- AI response evaluation
- Rubric-based scoring
- Prompt dataset preparation
- Error identification
- Instruction-following assessment
- Evaluator bias analysis
- Python data analysis
- Data visualization
- Technical documentation

## License

MIT License.

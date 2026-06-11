# One-Step Tree-of-Thought Reasoning Distillation into Small Language Models

A repository containing research on distilling Tree-of-Thought (ToT) reasoning capabilities into smaller, more efficient language models through prompt-guided imitation learning.

## Project Overview

This thesis project explores methods for distilling advanced reasoning capabilities from large language models into smaller models that can run more efficiently on resource-constrained environments. The focus is on Tree-of-Thought reasoning—a technique that enables language models to explore multiple reasoning paths simultaneously—and how to transfer these capabilities to smaller models.

## Repository Contents

- **Jupyter Notebooks** (82.1%): Experimental workflows, data analysis, and interactive demonstrations
- **Python Scripts** (17.9%): Core implementation, utilities, and training code

## Folder Structure

```
one_step_tot_thesis_public/
├── algorithm histories/                    # Version history and iteration logs of algorithm development
│   ├── final thesis versions/              # Final algorithm implementations used in the thesis
│   └── pre thesis 2 versions/              # Earlier algorithm iterations before thesis phase 2
├── final version (thesis)/                 # Complete thesis deliverables and datasets
│   ├── Linearizer script (suitable for final thesis teacher version)/  # Scripts for linearizing reasoning paths in teacher models
│   ├── deepseek test puzzles 901-1000/     # Test dataset containing puzzles 901-1000 for evaluation
│   ├── deepseek train puzzle 1-500/        # Training dataset containing puzzles 1-500 for model training
│   ├── report_raw/                         # Raw experimental results and performance metrics
│   ├── student training files/             # Training data and configurations for distilled student models
│   └── teacher/                            # Teacher model implementations and related files
└── README.md                               # This file
```

## Key Features

- Implementation of Tree-of-Thought reasoning patterns
- Prompt-guided imitation learning framework
- Distillation techniques for knowledge transfer to smaller models
- Experimental results and analysis

## Getting Started

1. Clone the repository
2. Install required dependencies
3. Review the Jupyter notebooks for experimental workflows
4. Run Python scripts for model training and evaluation
5. Explore the `final version (thesis)` folder for complete datasets and trained models

## Technologies Used

- Python
- Jupyter Notebook
- Language Model implementations

## Project Status

This is an active research repository. Check back for updates and additional documentation.

## License

Please refer to the repository for license information.

---

*This is the public version of the thesis research on distilling Tree-of-Thought reasoning into smaller language models.*

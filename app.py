import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    return


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # CraftQuest

    ### AI-Powered Cultural Experience Designer

    ---

    ## Product Question

    How can educators and cultural workshop organizers design personalized, hands-on cultural learning experiences using authentic museum artifacts and artificial intelligence?

    ## About CraftQuest

    CraftQuest helps educators and workshop organizers discover cultural artifacts and design meaningful educational workshops based on:

    - Cultural theme
    - Target age group
    - Available workshop duration

    The product will combine real museum data, SQL, and AI to generate personalized cultural workshop recommendations.

    ---

    Developed by Hoang Duc Dung (Dave)

    Babson College | OIM6301 - Final Project
    """)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()

# Cost of Exclusion: working rules

Read this before working in the repository. It records the project's purpose and the rules that have built up over its life, so anyone joining, people or Claude sessions, works from the same ground.

## Intention

The project makes short animations on what a country loses when its laws and institutions shut people out, and publishes the data behind those that use data. It starts with the exclusion of LGBT people and the costs that research has measured: in education, employment, health and emigration. The project began with the sources behind *Tourism Dollars = Classroom Dollars*, now listed in `SOURCES.md`; M.V. Lee Badgett's World Bank case study (2014) is a main source for the real-data work. Its readers are a general audience first, then the researchers, advocates and policymakers who work on these questions. The project is not concerned with earning income; its aim is to provide value to those readers.

Before adding a figure, scene, chart or piece, check it against these questions:

1. **Does it help?** It should help a viewer understand what exclusion costs, or give someone who works on the question a figure they can use. Striking but unsupported is not enough.
2. **Is it accurate?** Every figure comes from a named, public source, checked against that source. A viewer who catches one wrong fact stops trusting the rest, so verify before building, not after.
3. **Is it honest about what it shows?** Say how reliable each figure is (see "Reliability" below), whether it is measured or estimated, and that an association is not proof of cause.
4. **Could it cause harm?** The subject is high-stakes and political, and the people it is about may be in danger where they live. Never publish anything that could identify a person or a place where people gather. Do not single out or shame a country.
5. **Can they read it?** Plain language, short sentences, no jargon without an explanation. On screen, a viewer has seconds to read each line.

If a change fails one of these, raise it before building rather than working around it.

## Standing choices

- **No country is named in an animation's narrative.** The argument applies to exclusion anywhere. Countries may appear in the source list and in the data files. A figure taken from one country's case study is described by what it measures ("in one large economy, an estimated…"), not by the country's name.
- **No politicians or lawmakers are named.** Refer to the law, the session or the vote, not the people.
- **Neutral, accurate terms.** LGBT people, sexual minorities and gender minorities, as the source uses them; say which group a figure covers (a wage gap for gay men is not a gap for all LGBT people).
- **Two kinds of piece, always labeled.** A *real-data* piece shows published figures, each sourced and rated, with its sources and "association, not proof of cause" (where it applies) on screen; its README entry says it uses real data. An *illustrative* piece shows no values at all, for dramatic effect only: its axes and shapes carry no numbers, and both the piece and its description say so, for example "Illustrative: no data used. For dramatic effect only." An illustrative piece never shows a number, a scale or a chart that could be read as data. *Tourism Dollars = Classroom Dollars* (2026) is the first illustrative piece and stays as it is.
- **Illustrative pieces still rest on sources.** The argument an illustrative piece makes comes from the sources in `SOURCES.md`, listed with the piece.

## Reliability

Every figure used in a real-data piece gets a rating in `SOURCES.md`, with the reason for it:

- **High**: official or comprehensive data, regularly updated, consistent across countries (for example the ILGA World Database for laws, the Global Burden of Disease for disease totals).
- **Medium**: sound research with known gaps, such as a meta-analysis built mostly on data from rich countries.
- **Low**: scarce data, a projection, or an estimate that rests on stated assumptions.

A Low figure can still be used, but only with its assumptions stated next to it, and never presented as a measurement.

## Figures that need care

- **Cost totals are estimates.** M.V. Lee Badgett's World Bank case study (2014) sets out how to estimate the cost of exclusion but says that existing research does not allow a precise estimate. The often-quoted "up to 1.7% of GDP" comes from a preliminary 2014 presentation, and "0.1% to 1.4% of GDP" is Badgett's own back-of-the-envelope calculation, which she says is not in the report. Attribute either figure exactly that way, or estimate our own with every assumption stated.
- **Population size.** The share of people who are LGBT is self-reported and undercounted where saying so is dangerous. Show it as a range, from more than one source.
- **Health effects of hiding** are real but small, and run in both directions: the main meta-analysis finds more depression and anxiety but slightly less substance use. Do not present a simple chain from exclusion to drug use.
- **Laws on the books** are not the same as how they are enforced. Say which one a figure counts.

## Data and licenses

- Every figure cites its source, with the year and the population it covers.
- Respect each source's license and note it in `NOTICE` when its data is published here. The Global Burden of Disease (IHME) is for non-commercial use and needs a free account to download; the ILGA World Database asks for attribution; World Bank publications such as Badgett (2014) are CC BY 3.0 IGO.
- Raw downloads that a license or an account forbids sharing are not committed; the scripts or notes to rebuild them are.
- No keys, tokens or credentials in the repository, in any file or commit.

## Code and repository

- `media/` holds finished videos and their posters, real-data and illustrative alike; each piece's README entry says which kind it is. `SOURCES.md` lists every source: those the project began with, and those behind the real-data work, with their ratings.
- Data the animations draw on will live in `data/`, each file documented with its source link, year and license.
- The portfolio site (`ksekyere/ksekyere.github.io`) presents the pieces. Figures there come from this repository; note the commit they come from.
- Videos are 1920×1080, 30 frames per second, and must also read on a phone screen: large type, few words per frame.
- Each video's data lines come from a committed script that reads the committed data (for example `scripts/make_svg.py`), so anyone can rebuild them. Generated drawings (`lines.svg`) are not committed; the script recreates them. Each video has a storyboard in `storyboards/` that records what is on screen.
- Update `README.md` with every new piece or change in method.
- **Credits.** Videos carry no credit line. Credit goes in the README, on the portfolio site and on any page that presents the work, in the form "Maintained by <name> · Made with Claude", where <name> is the project's maintainer or a collaborator the maintainer has authorized. "Made with Claude" is included where Claude helped make the work.
- **Who can change the project.** The maintainer (currently Kofi Forkuo-Sekyere) and collaborators the maintainer has authorized. Collaborators follow this file like anyone else.

## Workflow

- Changes go through a branch and a pull request. Group related changes into one pull request per piece of work; small fixes can ride along.
- The maintainer, or a collaborator the maintainer has authorized to do so, reviews and merges. Do not merge, force-push or rewrite history without being asked.
- Before adding to a pull request's branch, check that the pull request is still open; if it has been merged, open a new one.
- Commit messages and pull request descriptions say what changed and why, in plain language.

## Style

- Plain language, as for a general reader. Define a term the first time it appears.
- Lead with the finding, then the caveat that changes how it reads.
- Charts and scenes: one message each; label values directly; keep a consistent color for the same thing throughout.

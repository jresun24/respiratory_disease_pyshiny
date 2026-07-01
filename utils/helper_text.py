from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from shiny.ui import modal_show, modal, modal_button
from htmltools import TagList, tags


def _load_bronze_sources():
    sources_path = Path(__file__).resolve().parents[2] / "data_lake" / "bronze" / "respiratory_disease_sources.py"
    spec = spec_from_file_location("respiratory_disease_sources", sources_path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bronze_sources = _load_bronze_sources()

about_text = TagList(
    tags.h3("About"),
    tags.br(),
    tags.p(
        """
        The app gives a visual overview of PM2.5 air pollution
        for different
        countries over the years and its potential relationship
        to respiratory
        diseases and their prevalence.
        """,
        style="""
        text-align: justify;
        word-break:break-word;
        hyphens: auto;
        """,
    ),
)

slider_text_map = tags.p(
    """
    Please use the slider below to choose the year. The map will
    reflect data for the input
    """,
    style="""
    text-align: justify;
    word-break:break-word;
    hyphens: auto;
    """,
)

slider_text_plot = tags.p(
    """
    Please use the slider below to change the years as well as the
    dropdown to select the countries to compare. By default, the mean
    data for the World is plotted.
    """,
    style="""
    text-align: justify;
    word-break:break-word;
    hyphens: auto;
    """,
)

dataset_information = TagList(
    tags.strong(tags.h3("Dataset Information")),
    tags.p(
        """
        For the app, we have chosen data from the World Bank and
        Organisation for Economic Co-operation and Development (OECD).
        Also, for the data regarding the Death Rate, we relied on
        Our World in Data. References
        to all three can be found below.
        """,
        style="""
        text-align: justify;
        word-break:break-word;
        hyphens: auto;
        """,
    ),
    tags.ul(
        tags.li(
            tags.a(
                "World Bank",
                href=bronze_sources.WORLD_BANK_PM25_URL,
            )
        ),
        tags.li(
            tags.a(
                "OECD",
                href=bronze_sources.OECD_PM25_URL,
            )
        ),
        tags.li(
            tags.a(
                "Our World in Data",
                href=bronze_sources.OUR_WORLD_IN_DATA_RESPIRATORY_DEATH_RATE_URL,
            )
        ),
    ),
)

missing_note = TagList(
    tags.p(
        tags.strong("Note: "),
        """
        For years 1990 to 2010, the PM2.5 data was collected
        at every
        five-year mark. That is, the PM2.5 data is only
        available for
        1990, 1995, 2000, 2005, 2010, and 2010 onwards.
        """,
        style="""
        font-size: 14px;
        text-align: justify;
        word-break:break-word;
        hyphens: auto;
        """,
    ),
)


def info_modal():
    modal_show(
        modal(
            tags.strong(tags.h3("Respiratory Diseases App")),
            tags.p(
                "Exploring Relationships between PM2.5 & Respiratory Diseases"
            ),
            tags.hr(),
            tags.strong(tags.h4("Problem Statement")),
            tags.p(
                """
            Air Pollution has always been a problem for the world and over
            the years, especially with the pandemic, the ambient air pollution
            seems to be a slow burn for the entire population of the planet.
            Through this app, we wish to explore the relationship between
            the PM2.5 particulate metric and the Death Rate
            (defined as deaths per 100,000) from respiratory
            illnesses over the world over the years.
            """,
                style="""
            text-align: justify;
            word-break:break-word;
            hyphens: auto;
            """,
            ),
            tags.hr(),
            dataset_information,
            tags.hr(),
            missing_note,
            size="l",
            easy_close=True,
            footer=modal_button("Close"),
        )
    )

from nicegui import ui, app
from typing import Optional
from datetime import datetime

from app.decision_service import (
    get_all_decisions,
    get_decision_by_id,
    record_user_choice,
    get_user_choices,
    get_choice_statistics,
)
from app.models import UserChoiceCreate, DecisionResponse


def apply_modern_theme():
    """Apply modern color scheme for professional appearance."""
    ui.colors(
        primary="#2563eb",  # Professional blue
        secondary="#64748b",  # Subtle gray
        accent="#10b981",  # Success green
        positive="#10b981",
        negative="#ef4444",  # Error red
        warning="#f59e0b",  # Warning amber
        info="#3b82f6",  # Info blue
    )


class TextStyles:
    """Reusable text styling classes."""

    HEADING = "text-2xl font-bold text-gray-800 mb-4"
    SUBHEADING = "text-lg font-semibold text-gray-700 mb-2"
    BODY = "text-base text-gray-600 leading-relaxed"
    CAPTION = "text-sm text-gray-500"
    METRICS = "text-sm text-gray-700 whitespace-pre-line font-mono bg-gray-50 p-3 rounded"


def create_risk_badge(risk_level: str) -> ui.element:
    """Create a colored badge for risk level."""
    color_map = {
        "Low": "bg-green-100 text-green-800",
        "Medium": "bg-yellow-100 text-yellow-800",
        "High": "bg-red-100 text-red-800",
    }
    return ui.label(risk_level).classes(
        f"px-2 py-1 rounded-full text-xs font-medium {color_map.get(risk_level, 'bg-gray-100 text-gray-800')}"
    )


def create_cost_display(cost_level: str) -> ui.element:
    """Create a visual display for cost level."""
    return ui.label(cost_level).classes("font-bold text-blue-600")


def create_confidence_bar(confidence: Optional[int]) -> ui.element:
    """Create a visual confidence level indicator."""
    if confidence is None:
        return ui.label("No confidence data").classes("text-gray-400 text-sm")

    color = "bg-green-500" if confidence >= 80 else "bg-yellow-500" if confidence >= 60 else "bg-red-500"

    with ui.row().classes("items-center gap-2"):
        ui.label(f"{confidence}%").classes("text-sm font-medium")
        with ui.element("div").classes("w-20 h-2 bg-gray-200 rounded"):
            ui.element("div").classes(f"{color} h-full rounded").style(f"width: {confidence}%")

    return ui.element()  # Return container for chaining


def create_decision_card(decision: DecisionResponse, on_click_callback) -> ui.element:
    """Create a card displaying decision summary."""
    with ui.card().classes("p-6 hover:shadow-lg transition-shadow cursor-pointer") as card:
        card.on(
            "click", lambda decision_id=decision.id: on_click_callback(decision_id) if decision_id is not None else None
        )

        ui.label(decision.title).classes(TextStyles.HEADING)

        # Context preview (first 150 characters)
        context_preview = decision.context[:150] + "..." if len(decision.context) > 150 else decision.context
        ui.label(context_preview).classes(TextStyles.BODY + " mb-4")

        with ui.row().classes("items-center gap-4 mb-2"):
            ui.label(f"{len(decision.options)} options").classes("text-sm text-gray-500")

            if decision.confidence_level is not None:
                ui.label("AI Confidence:").classes("text-sm text-gray-500")
                create_confidence_bar(decision.confidence_level)

        # Decision date
        created_date = datetime.fromisoformat(decision.created_at).strftime("%B %d, %Y")
        ui.label(f"Created: {created_date}").classes(TextStyles.CAPTION)

    return card


def create_option_card(option, decision_id: int, user_id: str, on_choice_callback) -> ui.element:
    """Create a card for a decision option."""
    with ui.card().classes(
        "p-4 border-2 border-transparent hover:border-blue-200 transition-colors cursor-pointer"
    ) as card:
        # Option text
        ui.label(option.option_text).classes("font-medium text-gray-800 mb-3 leading-relaxed")

        # Option details row
        with ui.row().classes("items-center gap-4 mb-3"):
            with ui.column().classes("gap-1"):
                ui.label("Cost").classes("text-xs text-gray-500 uppercase")
                create_cost_display(option.cost)

            with ui.column().classes("gap-1"):
                ui.label("Risk").classes("text-xs text-gray-500 uppercase")
                create_risk_badge(option.risk)

            with ui.column().classes("gap-1"):
                ui.label("Forecast").classes("text-xs text-gray-500 uppercase")
                ui.label(option.forecast).classes("text-sm text-gray-700")

        # Choose button
        ui.button(
            "Choose This Option",
            on_click=lambda e, opt_id=option.id: handle_option_choice(decision_id, opt_id, user_id, on_choice_callback),
        ).classes("w-full bg-blue-500 text-white hover:bg-blue-600")

    return card


async def handle_option_choice(decision_id: int, option_id: int, user_id: str, callback):
    """Handle user selecting an option."""
    try:
        # Show notes dialog
        with ui.dialog() as notes_dialog, ui.card().classes("w-96"):
            ui.label("Decision Notes").classes("text-lg font-bold mb-4")
            ui.label("Add any notes about your decision (optional):").classes("text-sm text-gray-600 mb-2")

            notes_input = (
                ui.textarea(placeholder="Your reasoning, concerns, or additional thoughts...")
                .classes("w-full mb-4")
                .props("rows=3")
            )

            with ui.row().classes("gap-2 justify-end"):
                ui.button("Cancel", on_click=lambda: notes_dialog.submit(None)).props("outline")
                ui.button("Confirm Choice", on_click=lambda: notes_dialog.submit(notes_input.value))

        notes = await notes_dialog

        if notes is not None:  # User didn't cancel
            choice_data = UserChoiceCreate(
                decision_id=decision_id,
                chosen_option_id=option_id,
                user_id=user_id,
                notes=notes if notes.strip() else None,
            )

            result = record_user_choice(choice_data)
            ui.notify(f"Decision recorded: {result.chosen_option_text}", type="positive")

            # Call callback to refresh UI
            if callback:
                callback()

    except Exception as e:
        ui.notify(f"Error recording decision: {str(e)}", type="negative")


def create_decision_detail_view(decision: DecisionResponse, user_id: str, on_back_callback) -> ui.element:
    """Create detailed view of a decision scenario."""
    with ui.column().classes("w-full max-w-4xl mx-auto p-6") as container:
        # Header with back button
        with ui.row().classes("items-center gap-4 mb-6"):
            ui.button("← Back to Dashboard", on_click=on_back_callback).props("outline").classes("px-4 py-2")

            ui.label("AI CEO Decision Dashboard").classes("text-xl font-bold text-primary")

        # Decision title
        ui.label(decision.title).classes("text-3xl font-bold text-gray-900 mb-6")

        # Main content in two columns
        with ui.row().classes("gap-8 w-full"):
            # Left column - Context and metrics
            with ui.column().classes("flex-1"):
                # Context section
                with ui.card().classes("p-6 mb-6"):
                    ui.label("Context & Business Problem").classes(TextStyles.SUBHEADING)
                    ui.label(decision.context).classes(TextStyles.BODY)

                # Key metrics section
                with ui.card().classes("p-6 mb-6"):
                    ui.label("Key Metrics & Data").classes(TextStyles.SUBHEADING)
                    ui.label(decision.key_metrics).classes(TextStyles.METRICS)

                # AI recommendation section
                if decision.ai_ceo_recommendation:
                    with ui.card().classes("p-6 border-l-4 border-blue-500 bg-blue-50"):
                        ui.label("AI CEO's Preliminary Recommendation").classes(
                            TextStyles.SUBHEADING + " text-blue-800"
                        )
                        ui.label(decision.ai_ceo_recommendation).classes(TextStyles.BODY + " text-blue-700")

                        if decision.confidence_level is not None:
                            with ui.row().classes("items-center gap-2 mt-3"):
                                ui.label("Confidence Level:").classes("text-sm font-medium text-blue-800")
                                create_confidence_bar(decision.confidence_level)

            # Right column - Options
            with ui.column().classes("w-96"):
                ui.label("Decision Options").classes(TextStyles.SUBHEADING)

                @ui.refreshable
                def options_section():
                    """Refreshable section for options (updates after user choice)."""
                    # Get current statistics
                    stats = get_choice_statistics(decision.id)

                    # Show voting statistics if any votes exist
                    if stats["total_votes"] > 0:
                        with ui.card().classes("p-4 mb-4 bg-green-50 border border-green-200"):
                            ui.label("Voting Results").classes("font-bold text-green-800 mb-2")
                            ui.label(f"Total votes: {stats['total_votes']}").classes("text-sm text-green-700")

                    # Create option cards
                    for option in sorted(decision.options, key=lambda x: x.order_index):
                        # Show vote count if available
                        vote_info = ""
                        if option.id in stats["option_statistics"]:
                            votes = stats["option_statistics"][option.id]["votes"]
                            if votes > 0:
                                percentage = (votes / stats["total_votes"] * 100) if stats["total_votes"] > 0 else 0
                                vote_info = f" ({votes} votes, {percentage:.1f}%)"

                        with ui.card().classes(
                            "p-4 mb-3 border-2 border-transparent hover:border-blue-200 transition-colors"
                        ):
                            # Option header with vote info
                            if vote_info:
                                ui.label(f"Option {option.order_index}{vote_info}").classes(
                                    "text-xs text-green-600 font-medium mb-1"
                                )
                            else:
                                ui.label(f"Option {option.order_index}").classes(
                                    "text-xs text-gray-500 font-medium mb-1"
                                )

                            ui.label(option.option_text).classes("font-medium text-gray-800 mb-3 leading-relaxed")

                            # Option details
                            with ui.row().classes("items-center gap-4 mb-3"):
                                with ui.column().classes("gap-1"):
                                    ui.label("Cost").classes("text-xs text-gray-500 uppercase")
                                    create_cost_display(option.cost)

                                with ui.column().classes("gap-1"):
                                    ui.label("Risk").classes("text-xs text-gray-500 uppercase")
                                    create_risk_badge(option.risk)

                                with ui.column().classes("gap-1"):
                                    ui.label("Forecast").classes("text-xs text-gray-500 uppercase")
                                    ui.label(option.forecast).classes("text-sm text-gray-700")

                            # Choose button
                            ui.button(
                                "Choose This Option",
                                on_click=lambda e, opt_id=option.id: handle_option_choice(
                                    decision.id, opt_id, user_id, options_section.refresh
                                ),
                            ).classes("w-full bg-blue-500 text-white hover:bg-blue-600")

                options_section()

        # User's previous choices section
        user_choices = get_user_choices(user_id)
        decision_choices = [choice for choice in user_choices if choice.decision_id == decision.id]

        if decision_choices:
            with ui.card().classes("p-6 mt-6 bg-gray-50"):
                ui.label("Your Previous Choices").classes(TextStyles.SUBHEADING)
                for choice in decision_choices:
                    with ui.row().classes("items-start gap-3 mb-2"):
                        ui.icon("check_circle").classes("text-green-500 mt-1")
                        with ui.column().classes("flex-1"):
                            ui.label(choice.chosen_option_text).classes("font-medium text-gray-800")
                            if choice.notes:
                                ui.label(f"Notes: {choice.notes}").classes("text-sm text-gray-600 mt-1")
                            choice_time = datetime.fromisoformat(choice.timestamp).strftime("%B %d, %Y at %I:%M %p")
                            ui.label(f"Decided on {choice_time}").classes("text-xs text-gray-500 mt-1")

    return container


def create_dashboard_view(user_id: str, on_decision_click_callback) -> ui.element:
    """Create the main dashboard view showing all decisions."""
    with ui.column().classes("w-full max-w-6xl mx-auto p-6") as container:
        # Header
        ui.label("AI CEO Decision Dashboard").classes("text-3xl font-bold text-primary mb-2")
        ui.label("Strategic Decision Scenarios for Board Review").classes("text-lg text-gray-600 mb-8")

        # User info and stats
        with ui.row().classes("items-center gap-6 mb-8"):
            ui.label(f"Logged in as: {user_id}").classes("text-sm text-gray-600")

            # User choice statistics
            user_choices = get_user_choices(user_id)
            total_decisions = len(get_all_decisions())
            decisions_made = len(set(choice.decision_id for choice in user_choices))

            ui.label(f"Decisions made: {decisions_made}/{total_decisions}").classes("text-sm text-primary font-medium")

        @ui.refreshable
        def decisions_grid():
            """Refreshable grid of decision cards."""
            decisions = get_all_decisions()

            if not decisions:
                with ui.card().classes("p-8 text-center"):
                    ui.icon("info").classes("text-4xl text-gray-400 mb-2")
                    ui.label("No decision scenarios available").classes("text-lg text-gray-600")
                    ui.label("Decision scenarios will appear here once they are created.").classes(
                        "text-sm text-gray-500"
                    )
                return

            # Decisions grid
            with ui.grid(columns=2).classes("gap-6 w-full"):
                for decision in decisions:
                    create_decision_card(decision, on_decision_click_callback)

        decisions_grid()

        # Quick stats section
        if get_all_decisions():
            with ui.card().classes("p-6 mt-8 bg-gradient-to-r from-blue-50 to-indigo-50"):
                ui.label("Dashboard Statistics").classes(TextStyles.SUBHEADING)

                decisions = get_all_decisions()
                total_options = sum(len(d.options) for d in decisions)

                with ui.row().classes("gap-8"):
                    with ui.column().classes("text-center"):
                        ui.label(str(len(decisions))).classes("text-2xl font-bold text-primary")
                        ui.label("Total Scenarios").classes("text-sm text-gray-600")

                    with ui.column().classes("text-center"):
                        ui.label(str(total_options)).classes("text-2xl font-bold text-primary")
                        ui.label("Total Options").classes("text-sm text-gray-600")

                    with ui.column().classes("text-center"):
                        ui.label(str(len(user_choices))).classes("text-2xl font-bold text-primary")
                        ui.label("Your Choices").classes("text-sm text-gray-600")

    return container


def create():
    """Create and register the dashboard routes."""
    apply_modern_theme()

    @ui.page("/")
    def dashboard_page():
        """Main dashboard page showing all decisions."""
        current_user = app.storage.user.get("user_id", "admin")

        def show_decision_detail(decision_id: int):
            """Navigate to decision detail view."""
            ui.navigate.to(f"/decision/{decision_id}")

        create_dashboard_view(current_user, show_decision_detail)

    @ui.page("/decision/{decision_id}")
    def decision_detail_page(decision_id: int):
        """Decision detail page."""
        current_user = app.storage.user.get("user_id", "admin")

        decision = get_decision_by_id(decision_id)
        if decision is None:
            with ui.column().classes("w-full max-w-2xl mx-auto p-6 text-center"):
                ui.icon("error").classes("text-6xl text-red-400 mb-4")
                ui.label("Decision Not Found").classes("text-2xl font-bold text-gray-800 mb-2")
                ui.label(f"No decision found with ID: {decision_id}").classes("text-gray-600 mb-4")
                ui.button("← Back to Dashboard", on_click=lambda: ui.navigate.to("/")).classes("px-6 py-2")
            return

        def go_back():
            """Return to dashboard."""
            ui.navigate.to("/")

        create_decision_detail_view(decision, current_user, go_back)

    @ui.page("/user-choices")
    def user_choices_page():
        """Page showing user's choice history."""
        current_user = app.storage.user.get("user_id", "admin")

        with ui.column().classes("w-full max-w-4xl mx-auto p-6"):
            # Header
            with ui.row().classes("items-center gap-4 mb-6"):
                ui.button("← Back to Dashboard", on_click=lambda: ui.navigate.to("/")).props("outline")
                ui.label("Your Decision History").classes("text-2xl font-bold text-primary")

            # User choices
            user_choices = get_user_choices(current_user)

            if not user_choices:
                with ui.card().classes("p-8 text-center"):
                    ui.icon("history").classes("text-4xl text-gray-400 mb-2")
                    ui.label("No decisions made yet").classes("text-lg text-gray-600")
                    ui.label("Your decision history will appear here after you make choices.").classes(
                        "text-sm text-gray-500"
                    )
                return

            # Choice history cards
            for choice in user_choices:
                with ui.card().classes("p-6 mb-4"):
                    # Decision title and choice
                    ui.label(choice.decision_title).classes("text-lg font-bold text-gray-800 mb-2")
                    ui.label(f"Your choice: {choice.chosen_option_text}").classes("text-blue-600 font-medium mb-2")

                    # Notes if available
                    if choice.notes:
                        ui.label(f"Your notes: {choice.notes}").classes("text-gray-700 italic mb-2")

                    # Timestamp
                    choice_time = datetime.fromisoformat(choice.timestamp).strftime("%B %d, %Y at %I:%M %p")
                    ui.label(f"Decided on {choice_time}").classes("text-sm text-gray-500")

                    # Link to view decision again
                    ui.link("View Decision Details", f"/decision/{choice.decision_id}").classes(
                        "text-blue-500 text-sm mt-2"
                    )


# Navigation menu component
def create_navigation_menu():
    """Create navigation menu."""
    with ui.row().classes("gap-4 mb-6"):
        ui.link("Dashboard", "/").classes("text-blue-600 hover:text-blue-800")
        ui.link("My Choices", "/user-choices").classes("text-blue-600 hover:text-blue-800")

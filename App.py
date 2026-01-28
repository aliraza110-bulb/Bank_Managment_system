"""
Bank Management System - Professional Dash Web Application
Features: Email authentication, deposits, transfers, transaction history
Created by ali raaza with love ❤️
"""

import dash
import dash_bootstrap_components as dbc
from dash import html, dcc, Input, Output, State, callback
from bank import Bank

# Initialize Bank and Dash app
bank = Bank()
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server

# ==================== LAYOUT COMPONENTS ====================

def get_navbar():
    """Create sticky top navigation bar"""
    return dbc.Navbar(
        dbc.Container([
            dbc.Row([
                dbc.Col(html.H2("🏦 SecureBank Elite", className="mb-0 text-white fw-bold"), width="auto"),
                dbc.Col(html.P("Professional Banking Solutions with Advanced Security", className="mb-0 text-white-50 small"), width="auto"),
                dbc.Col(width=True),
                dbc.Col(
                    dbc.Button("Logout", id="logout-btn-nav", className="btn btn-outline-light fw-bold", style={"display": "none"}),
                    width="auto"
                )
            ], align="center"),
        ], fluid=True),
        color="#001f3f",
        dark=True,
        sticky="top",
        className="shadow-lg mb-4"
    )

def get_password_requirements():
    """Display password requirements"""
    return dbc.Card([
        dbc.CardHeader(html.H6("🔐 Password Requirements:", className="mb-0 text-muted"), className="bg-light"),
        dbc.CardBody([
            html.Div([
                html.Small("✓ Minimum 8 characters", className="d-block text-secondary"),
                html.Small("✓ Uppercase letters (A-Z)", className="d-block text-secondary"),
                html.Small("✓ Lowercase letters (a-z)", className="d-block text-secondary"),
                html.Small("✓ Numbers (0-9)", className="d-block text-secondary"),
                html.Small("✓ Special characters (!@#$%^&*)", className="d-block text-secondary"),
            ], className="small")
        ], className="p-3")
    ], className="border border-info")

def get_login_form():
    """Create professional login/create account form"""
    return dbc.Container(
        dbc.Row(
            dbc.Col(
                html.Div([
                    # Header Section
                    dbc.Card([
                        dbc.CardBody([
                            html.Div(className="text-center mb-4"),
                            html.H2("🏦 SecureBank Elite", className="text-center text-primary fw-bold mb-2"),
                            html.H6("Professional Banking Platform", className="text-center text-muted mb-0"),
                        ])
                    ], className="border-0 bg-light"),
                    
                    # Login Card
                    dbc.Card([
                        dbc.CardBody([
                            html.P("Login to Your Account", className="text-center h5 fw-bold text-primary mb-4"),
                            
                            # Full Name Input
                            dbc.Row([dbc.Col([
                                dbc.Label("Full Name", className="fw-bold text-dark"),
                                dbc.Input(id="name", type="text", placeholder="Enter your full name", className="form-control-lg border-2", style={"borderColor": "#001f3f"})
                            ])], className="mb-4"),
                            
                            # Email Input
                            dbc.Row([dbc.Col([
                                dbc.Label("Email Address", className="fw-bold text-dark"),
                                dbc.Input(id="email", type="email", placeholder="example@email.com", className="form-control-lg border-2", style={"borderColor": "#001f3f"})
                            ])], className="mb-4"),
                            
                            # Password Input
                            dbc.Row([dbc.Col([
                                dbc.Label("Password", className="fw-bold text-dark"),
                                dbc.Input(id="password", type="password", placeholder="Enter strong password", className="form-control-lg border-2", style={"borderColor": "#001f3f"})
                            ])], className="mb-4"),
                            
                            # Alert Message
                            html.Div(id="login-alert", className="mb-4"),
                            
                            # Login and Create Account Buttons
                            dbc.Row([
                                dbc.Col(dbc.Button("Login", id="login-btn", color="primary", size="lg", className="w-100 fw-bold", style={"backgroundColor": "#001f3f", "borderColor": "#001f3f"}), width=6, className="pe-2"),
                                dbc.Col(dbc.Button("Create Account", id="register-btn", color="success", size="lg", className="w-100 fw-bold"), width=6, className="ps-2")
                            ], className="g-2 mb-3"),
                            
                            # Password Requirements
                            get_password_requirements()
                        ])
                    ], className="shadow-lg border-0")
                ]),
                width=12, md=8, lg=5, className="my-5"
            ),
            justify="center"
        ),
        fluid=True,
        className="bg-gradient py-5",
        style={"background": "linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)", "minHeight": "100vh"}
    )

def get_dashboard():
    """Create professional dashboard for authenticated users"""
    return dbc.Container([
        # Welcome Banner
        dbc.Alert(
            dbc.Row([
                dbc.Col([html.H5(id="welcome-banner", className="mb-0 fw-bold text-white")], width="auto"),
                dbc.Col(width=True)
            ]),
            color="primary",
            className="mb-4 shadow-sm",
            style={"backgroundColor": "#001f3f"}
        ),
        
        # Top Info Cards
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.P("💰 Current Balance", className="text-muted mb-2 fw-bold small"),
                        html.H2(id="balance-display", className="text-success fw-bold"),
                        html.Hr(className="my-2"),
                        html.P("Account Balance", className="text-secondary mb-0 small")
                    ])
                ], className="shadow-md border-0 h-100", style={"borderLeft": "5px solid #28a745"})
            ], width=12, md=6, lg=4, className="mb-4"),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.P("📊 Account Status", className="text-muted mb-2 fw-bold small"),
                        dbc.Row([
                            dbc.Col([
                                html.H6("Transactions", className="text-secondary small"),
                                html.H4(id="trans-count", className="text-info fw-bold")
                            ]),
                            dbc.Col([
                                html.H6("Status", className="text-secondary small"),
                                html.H6("🟢 Active", className="text-success fw-bold small")
                            ])
                        ])
                    ])
                ], className="shadow-md border-0 h-100", style={"borderLeft": "5px solid #17a2b8"})
            ], width=12, md=6, lg=4, className="mb-4"),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.P("📧 Account Email", className="text-muted mb-2 fw-bold small"),
                        html.P(id="user-email", className="text-secondary small fw-bold"),
                        html.Hr(className="my-2"),
                        dbc.Button("Refresh", id="refresh-btn", color="secondary", size="sm", className="w-100", outline=True)
                    ])
                ], className="shadow-md border-0 h-100", style={"borderLeft": "5px solid #6c757d"})
            ], width=12, md=6, lg=4, className="mb-4")
        ], className="mb-4"),
        
        # Transaction Actions
        dbc.Row([
            # Deposit Card
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("💵 Deposit Money", className="mb-0 fw-bold"), className="bg-success text-white"),
                    dbc.CardBody([
                        dbc.Row([
                            dbc.Col([
                                dbc.Label("Amount (USD)", className="fw-bold small"),
                                dbc.Input(id="deposit-amount", type="number", placeholder="0.00", min=0.01, step=0.01, className="form-control-lg border-2")
                            ])
                        ], className="mb-3"),
                        dbc.Button("💳 Deposit Now", id="deposit-btn", color="success", size="lg", className="w-100 fw-bold")
                    ])
                ], className="shadow-md border-0 h-100")
            ], width=12, md=6, lg=4, className="mb-4"),
            
            # Transfer Card
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("🔄 Transfer Money", className="mb-0 fw-bold"), className="bg-info text-white"),
                    dbc.CardBody([
                        dbc.Row([
                            dbc.Col([
                                dbc.Label("Recipient Email", className="fw-bold small"),
                                dbc.Input(id="transfer-email", type="email", placeholder="recipient@email.com", className="form-control")
                            ], className="mb-3"),
                            dbc.Col([
                                dbc.Label("Amount (USD)", className="fw-bold small"),
                                dbc.Input(id="transfer-amount", type="number", placeholder="0.00", min=0.01, step=0.01, className="form-control")
                            ], className="mb-3")
                        ]),
                        dbc.Button("🚀 Send Transfer", id="transfer-btn", color="info", size="lg", className="w-100 fw-bold")
                    ])
                ], className="shadow-md border-0 h-100")
            ], width=12, md=6, lg=4, className="mb-4"),
            
            # Account Menu
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("⚙️ Account Options", className="mb-0 fw-bold"), className="bg-secondary text-white"),
                    dbc.CardBody([
                        dbc.Button("🚪 Logout", id="logout-btn", color="danger", size="lg", className="w-100 fw-bold mb-2"),
                        dbc.Button("🗑️ Clear Form", id="clear-btn", color="secondary", size="sm", className="w-100", outline=True)
                    ])
                ], className="shadow-md border-0 h-100")
            ], width=12, md=6, lg=4, className="mb-4")
        ], className="mb-4"),
        
        # Alert Messages
        html.Div(id="action-alert", className="mb-3"),
        
        # Transaction History
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("📋 Recent Transactions", className="mb-0 fw-bold"), className="bg-primary text-white", style={"backgroundColor": "#001f3f"}),
                    dbc.CardBody([html.Div(id="trans-history")], style={"maxHeight": "500px", "overflowY": "auto"})
                ], className="shadow-md border-0")
            ], width=12)
        ])
    ], fluid=True, className="py-4", style={"backgroundColor": "#f8f9fa"})

def get_footer():
    """Create professional footer"""
    return html.Footer(
        dbc.Container([
            html.Hr(className="my-4"),
            dbc.Row([
                dbc.Col(
                    html.P("✨ Created with ❤️ by ali raza | 2026 SecureBank Elite © All Rights Reserved", 
                           className="text-center text-muted small mb-0"),
                    width=12
                )
            ])
        ], fluid=True),
        className="bg-light mt-5 py-4 border-top"
    )

# ==================== APP LAYOUT ====================

app.layout = dbc.Container([
    dcc.Store(id="auth-state"),
    get_navbar(),
    html.Div(id="login-section", children=[get_login_form()]),
    html.Div(id="dashboard-section", style={"display": "none"}, children=[get_dashboard()]),
    get_footer()
], fluid=True, className="p-0")

# ==================== CALLBACKS ====================

@callback(
    Output("login-alert", "children"),
    Output("auth-state", "data"),
    Input("login-btn", "n_clicks"),
    Input("register-btn", "n_clicks"),
    State("name", "value"),
    State("email", "value"),
    State("password", "value"),
    prevent_initial_call=True
)
def handle_login_register(login_clicks, register_clicks, name, email, password):
    """Handle login and registration with error handling"""
    try:
        from dash import ctx
        
        if not ctx.triggered:
            return "", None
        
        button_id = ctx.triggered[0]["prop_id"].split(".")[0]
        
        # Validation
        if not name or not email or not password:
            alert = dbc.Alert("⚠️ Please fill all fields!", color="warning", className="mb-0", icon=True)
            return alert, None
        
        if button_id == "register-btn":
            msg = bank.register(name, email, password)
            color = "success" if "✓" in msg else "danger"
            alert = dbc.Alert(msg, color=color, className="mb-0", icon=True)
            return alert, None
        
        elif button_id == "login-btn":
            if bank.login(name, email, password):
                alert = dbc.Alert("✓ Login successful!", color="success", className="mb-0", icon=True)
                return alert, "authenticated"
            else:
                alert = dbc.Alert("✗ Invalid credentials! Please check your email and password.", color="danger", className="mb-0", icon=True)
                return alert, None
        
        return "", None
    except Exception as e:
        alert = dbc.Alert(f"⚠️ Error: {str(e)}", color="danger", className="mb-0", icon=True)
        return alert, None

@callback(
    Output("login-section", "style"),
    Output("dashboard-section", "style"),
    Output("logout-btn-nav", "style"),
    Input("auth-state", "data"),
    prevent_initial_call=True
)
def update_sections_visibility(auth_state):
    """Update visibility of login/dashboard sections based on auth state"""
    if auth_state == "authenticated":
        return {"display": "none"}, {"display": "block"}, {"display": "block"}
    return {"display": "block"}, {"display": "none"}, {"display": "none"}

@callback(
    Output("welcome-banner", "children"),
    Output("balance-display", "children"),
    Output("user-email", "children"),
    Output("trans-count", "children"),
    Output("trans-history", "children"),
    Input("dashboard-section", "style"),
    Input("deposit-btn", "n_clicks"),
    Input("transfer-btn", "n_clicks"),
    Input("refresh-btn", "n_clicks"),
    prevent_initial_call=True
)
def update_dashboard_display(dash_style, dep_clicks, trans_clicks, refresh_clicks):
    """Update dashboard display after any action with error handling"""
    try:
        if not bank.current_user:
            return "", "", "", "0", ""
        
        balance = bank.get_balance()
        user_name = bank.get_user_name()
        user_email = bank.get_user_email()
        trans_count = len(bank.get_transaction_history())
        history = format_transaction_history()
        
        welcome_text = f"👋 Welcome back, {user_name}! Your account is secure and active."
        return welcome_text, f"${balance:.2f}", user_email, str(trans_count), history
    except Exception as e:
        error_msg = f"Error loading dashboard: {str(e)}"
        return error_msg, "Error", "Error", "0", dbc.Alert(f"⚠️ {error_msg}", color="danger", icon=True)

@callback(
    Output("action-alert", "children"),
    Input("deposit-btn", "n_clicks"),
    Input("transfer-btn", "n_clicks"),
    Input("clear-btn", "n_clicks"),
    State("deposit-amount", "value"),
    State("transfer-amount", "value"),
    State("transfer-email", "value"),
    prevent_initial_call=True
)
def handle_deposit_transfer_clear(dep_clicks, trans_clicks, clear_clicks, dep_amt, trans_amt, trans_email):
    """Handle deposit, transfer, and clear form actions with error handling"""
    try:
        from dash import ctx
        
        if not ctx.triggered:
            return ""
        
        button_id = ctx.triggered[0]["prop_id"].split(".")[0]
        
        if button_id == "deposit-btn":
            if not bank.current_user:
                return dbc.Alert("✗ Please login first!", color="danger", icon=True)
            
            if not dep_amt or dep_amt <= 0:
                return dbc.Alert("✗ Enter a valid amount!", color="warning", icon=True)
            
            msg = bank.add_cash(dep_amt)
            color = "success" if "✓" in msg else "danger"
            return dbc.Alert(msg, color=color, icon=True)
        
        elif button_id == "transfer-btn":
            if not bank.current_user:
                return dbc.Alert("✗ Please login first!", color="danger", icon=True)
            
            if not trans_email or not trans_amt or trans_amt <= 0:
                return dbc.Alert("✗ Please fill all transfer fields correctly!", color="warning", icon=True)
            
            msg = bank.transfer_cash(trans_email, trans_amt)
            color = "success" if "✓" in msg else "danger"
            return dbc.Alert(msg, color=color, icon=True)
        
        elif button_id == "clear-btn":
            return dbc.Alert("✓ Form cleared", color="info", icon=True)
        
        return ""
    except Exception as e:
        error_msg = f"Error processing request: {str(e)}"
        return dbc.Alert(f"⚠️ {error_msg}", color="danger", icon=True)

@callback(
    Output("action-alert", "children", allow_duplicate=True),
    Output("auth-state", "data", allow_duplicate=True),
    Input("logout-btn", "n_clicks"),
    Input("logout-btn-nav", "n_clicks"),
    prevent_initial_call=True
)
def handle_logout(logout_clicks, logout_nav_clicks):
    """Handle logout action with error handling"""
    try:
        bank.logout()
        return dbc.Alert("✓ Logged out successfully!", color="success", icon=True), "logged_out"
    except Exception as e:
        error_msg = f"Logout error: {str(e)}"
        return dbc.Alert(f"⚠️ {error_msg}", color="danger", icon=True), "logged_out"

@callback(
    Output("name", "value"),
    Output("email", "value"),
    Output("password", "value"),
    Output("deposit-amount", "value"),
    Output("transfer-amount", "value"),
    Output("transfer-email", "value"),
    Input("login-btn", "n_clicks"),
    Input("register-btn", "n_clicks"),
    Input("deposit-btn", "n_clicks"),
    Input("transfer-btn", "n_clicks"),
    Input("clear-btn", "n_clicks"),
    prevent_initial_call=True
)
def clear_form_fields(login_clicks, register_clicks, deposit_clicks, transfer_clicks, clear_clicks):
    """Clear form inputs after successful actions"""
    return "", "", "", None, None, ""

# ==================== HELPER FUNCTIONS ====================

def format_transaction_history():
    """Format transaction history as a professional table with error handling"""
    try:
        transactions = bank.get_transaction_history()
        
        if not transactions:
            return dbc.Alert("📭 No transactions yet. Make your first deposit!", color="info", className="mb-0", icon=True)
        
        rows = []
        for trans_type, amount, recipient_email, timestamp in transactions:
            try:
                badge_color = "success" if "Deposit" in trans_type else "warning"
                recipient_text = f"to {recipient_email}" if recipient_email and "Transfer" in trans_type else "—"
                
                rows.append(
                    dbc.Row([
                        dbc.Col(html.Span(trans_type, className=f"badge bg-{badge_color}"), width=2, className="d-flex align-items-center"),
                        dbc.Col(html.Strong(f"${amount:.2f}"), width=2, className="d-flex align-items-center"),
                        dbc.Col(html.Small(recipient_text, className="text-muted"), width=4, className="d-flex align-items-center"),
                        dbc.Col(html.Small(timestamp, className="text-muted"), width=4, className="d-flex align-items-center")
                    ], className="mb-2 pb-2 border-bottom")
                )
            except Exception as e:
                print(f"Error formatting transaction: {str(e)}")
                continue
        
        if not rows:
            return dbc.Alert("⚠️ Error loading transactions", color="warning", className="mb-0", icon=True)
        
        return html.Div([
            dbc.Row([
                dbc.Col(html.Strong("Type"), width=2, className="small fw-bold"),
                dbc.Col(html.Strong("Amount"), width=2, className="small fw-bold"),
                dbc.Col(html.Strong("Details"), width=4, className="small fw-bold"),
                dbc.Col(html.Strong("Date/Time"), width=4, className="small fw-bold")
            ], className="mb-3 pb-2 border-bottom"),
            html.Div(rows)
        ])
    except Exception as e:
        error_msg = f"Error loading transaction history: {str(e)}"
        return dbc.Alert(f"⚠️ {error_msg}", color="danger", className="mb-0", icon=True)

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=8050)



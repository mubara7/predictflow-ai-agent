import logging

class PredictFlowState:
    """Simulating ADK 2.0 Stateful Agent Memory Context across asynchronous node jumps."""
    def __init__(self, raw_input: dict):
        self.inputs = raw_input
        self.sanitized_inputs = {}
        self.prediction_value = 0.0
        self.insights = []
        self.status = "PENDING"
        self.security_flag = False
        self.human_review_required = False
        self.ai_executive_brief = ""  # Top-12 Advanced Context Slot
        self.review_comments = ""

class PredictFlowAgentGraph:
    """Stateful Workflow Graph controlling Enterprise Forecasting Lifecycle checkpoints."""
    def __init__(self, config: dict):
        self.config = config
        self.business_thresholds = config.get("business_rules", {})
        logging.info("PredictFlow Stateful Graph Orchestrator Initialized Successfully.")

    def security_guard_node(self, state: PredictFlowState) -> PredictFlowState:
        """Node 1: Evaluates inputs for Prompt Injections and filters out sensitive PII details."""
        from src.security import detect_prompt_injection, redact_pii_data
        
        logging.info(f"Transitioning to Security Node. Current State Status: {state.status}")
        if detect_prompt_injection(state.inputs):
            state.security_flag = True
            state.status = "BLOCKED_SECURITY_VIOLATION"
            print("🚨 Security Alert: Prompt Injection Vector Blocked!")
            return state
            
        state.sanitized_inputs = redact_pii_data(state.inputs)
        state.status = "SANITIZED"
        logging.info("Security Node completed. Payload sanitized successfully.")
        return state

    def forecasting_engine_node(self, state: PredictFlowState) -> PredictFlowState:
        """Node 2: Executes the Scikit-Learn matrix inference logic via the fallback engine."""
        if state.status == "BLOCKED_SECURITY_VIOLATION":
            return state
            
        logging.info("Transitioning to ML Forecasting Inference Node.")
        from src.forecasting import execute_model_prediction
        state.prediction_value = execute_model_prediction(state.sanitized_inputs)
        state.status = "PROCESSED"
        logging.info(f"Inference complete. Value Computed: ${state.prediction_value}")
        return state

    def risk_assessment_node(self, state: PredictFlowState) -> PredictFlowState:
        """Node 3: Evaluation node tracking systemic variances to trigger Human Intervention or LLM reasoning."""
        if state.status != "PROCESSED":
            return state
            
        logging.info("Transitioning to Risk Assessment Gateway Node.")
        last_week_sales = float(state.sanitized_inputs.get("Sales_Last_Week", 30000.0))
        if last_week_sales > 0:
            drop_pct = ((last_week_sales - state.prediction_value) / last_week_sales) * 100
            critical_threshold = self.business_thresholds.get("critical_sales_drop_percentage", 30.0)
            
            # If sales drop cross the threshold, pause execution and evoke LLM reasoning
            if drop_pct >= critical_threshold:
                from src.forecasting import generate_ai_executive_brief
                state.human_review_required = True
                state.status = "PAUSED_FOR_HITL_REVIEW"
                
                # Dynamic Generative AI Insights Hook
                state.ai_executive_brief = generate_ai_executive_brief(state.sanitized_inputs, state.prediction_value, drop_pct)
                
                logging.warning(f"CRITICAL ANOMALY: Sales dropped by {drop_pct:.1f}%. State execution PAUSED for HITL.")
                print(f"\n⚠️ [ADK Graph Risk Trigger]: Workflow Paused for Manager Review.")
                print(f"🤖 Gemini Strategic Advisory:\n\"{state.ai_executive_brief}\"\n")
                return state
                
        state.status = "COMPLETED_AND_APPROVED"
        logging.info("Workflow life-cycle reached terminal state: Approved.")
        return state

    def resolve_human_review(self, state: PredictFlowState, manager_action: str, comments: str) -> PredictFlowState:
        """Node 4 (HITL Endpoint): Processes corporate executive override inputs to resume pipeline state."""
        if state.status == "PAUSED_FOR_HITL_REVIEW":
            state.review_comments = comments
            if manager_action.upper() == "APPROVE":
                state.status = "COMPLETED_AND_APPROVED"
                state.human_review_required = False
                logging.info(f"HITL Resolved: Approved by Manager. Notes: {comments}")
                print(f"✅ Human-in-the-Loop Override: Manager approved action.")
            else:
                state.status = "REJECTED_BY_MANAGEMENT"
                logging.error(f"HITL Resolved: Rejected by Manager. Notes: {comments}")
                print(f"❌ Human-in-the-Loop Override: Project architecture rejected.")
        return state
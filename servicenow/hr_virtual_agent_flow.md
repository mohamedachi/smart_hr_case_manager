# Virtual Agent Flow (example)
1. User asks a policy question via Virtual Agent.
2. Virtual Agent calls ga('hr_policy_lookup') which invokes external HR agent service.
3. Service returns answer and suggests creating a case or taking action (e.g., start onboarding).
4. If user approves, Flow Designer creates HR case and triggers n8n for provisioning tasks.

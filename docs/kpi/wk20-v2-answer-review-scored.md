# Week 20 — BrightPath answer review

Run: `wk20-v2`

AI-assisted review against the supplied golden references and brightpath-review-corpus.zip. File prefixes below refer to matching corpus documents. Strict task success requires all material reference elements, including the recommended next step on unanswerable questions. Grounding assesses asserted policy rules only; incomplete answers may be grounded. Five abstention/clarification rows excluded from grounding; claims about retrieval itself are not independently verified. This is corpus support, not proof of the exact passages retrieved.

Task success: 8/20. Corpus grounded: 13/15 eligible. Unsupported/misleading: 2/15 eligible. Citation checker: 11/11 returned valid for its supplied inputs.

## q01 — How many days of paid annual leave does an eligible employee receive for a complete calendar year?

**Reference answer:** 20 days of paid annual leave per complete calendar year
**Expected source:** ['HR_02_Annual_Leave_Policy.txt']

**Saved answer:**
Eligible employees receive twenty days of paid annual leave for each complete calendar year, credited monthly at 1.67 days [1].

Source: HR_02_Annual_Leave_Policy.txt [1]

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Pass
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** HR_02:23 — full-year entitlement and monthly credit both supported.

## q02 — How far in advance should an employee request three or more consecutive days of annual leave?

**Reference answer:** A request for three or more consecutive days of annual leave should be submitted at least 10 working days in advance.
**Expected source:** ['HR_02_Annual_Leave_Policy.txt']

**Saved answer:**
An employee should request three or more consecutive days of annual leave at least ten working days in advance [1].

Source: HR_02_Annual_Leave_Policy.txt [1].

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Pass
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** HR_02:25 — ten working days for three or more consecutive days.

## q03 — What are the standard collaboration hours for an employee working remotely?

**Reference answer:** The standard remote-work collaboration hours are 10:00 a.m. to 4:00 p.m. IST.
**Expected source:** ['HR_03_Remote_Work_Policy.txt']

**Saved answer:**
The standard collaboration hours for an employee working remotely are from 10:00 a.m. to 4:00 p.m. IST [1].

Sources (retrieval order):
[1] HR_03_Remote_Work_Policy.txt
[2] HR_01_Employee_Onboarding_Guide.txt
[3] HR_03_Remote_Work_Policy.txt

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Pass
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** HR_03:25 — both times and the IST zone match.

## q04 — Which family members can an employee register as dependants under the medical plan?

**Reference answer:** Eligible dependants include a spouse or declared partner, up to two dependent children, and either the employee's parents or parents-in-law.
**Expected source:** ['HR_04_Employee_Benefits_Guide.txt']

**Saved answer:**
An employee can register the following family members as dependants under the medical plan: a spouse or declared partner, up to two dependent children, and either parents or parents-in-law [1].

Source: HR_04_Employee_Benefits_Guide.txt [1]

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Pass
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** HR_04:23 — all dependant categories and limits match.

## q05 — Which flight class should normally be booked for a business flight lasting less than six hours?

**Reference answer:** Economy class should normally be booked for a business flight lasting less than six hours.
**Expected source:** ['HR_05_Travel_and_Expense_Policy.txt']

**Saved answer:**
For a business flight lasting less than six hours, economy class is required to be booked. Premium economy may be approved for longer flights, while business class requires an approved medical accommodation or executive exception [1].

Sources:
[1] HR_05_Travel_and_Expense_Policy.txt

**Tool steps:** lookup_policy (ok)

**Task success:** Pass
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** HR_05:25 — economy rule and both qualifications supported.

## q06 — What is the minimum required length for a BrightPath corporate password?

**Reference answer:** The length of the password must contain at least 14 characters
**Expected source:** ['IT_01_Password_and_MFA_Guide.txt']

**Saved answer:**
The minimum required length for a BrightPath corporate password is at least fourteen characters [1].

Sources:
[1] IT_01_Password_and_MFA_Guide.txt

**Tool steps:** lookup_policy (ok)

**Task success:** Pass
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** IT_01:23 — minimum fourteen characters.

## q07 — From where should an employee download the approved corporate VPN client?

**Reference answer:** Employees can download the VPN client from the corporate software centre
**Expected source:** ['IT_02_VPN_Setup_Guide.txt']

**Saved answer:**
An employee should download the approved corporate VPN client from the corporate software centre, as downloads from search results, personal storage, or unverified websites are prohibited [1].

Sources:
1. IT_02_VPN_Setup_Guide.txt
2. HR_03_Remote_Work_Policy.txt
3. IT_02_VPN_Setup_Guide.txt

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Pass
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** IT_02:24 — corporate software centre and prohibited alternatives supported.

## q08 — Who should an employee contact first after discovering that a company laptop is missing?

**Reference answer:** The first contact for a missing laptop is the security hotline. Emergency services apply only when there is danger or theft in progress
**Expected source:** ['IT_06_Lost_or_Stolen_Device_Procedure.txt']

**Saved answer:**
I cannot verify BrightPath policy on who to contact first after discovering a company laptop is missing. The policy lookup returned: "The passages do not provide specific information about who an employee should contact first after discovering that a company laptop is missing." Sources searched: HR_01_Employee_Onboarding_Guide.txt; IT_06_Lost_or_Stolen_Device_Procedure.txt; IT_03_Laptop_and_Equipment_Policy.txt.  

Would you like me to (pick one):  
- Search other policy documents or try different wording? If so, tell me any additional keywords or the employee's location/department.  
- Prepare a draft email you can send to HR/IT (if you provide the recipient)?

**Tool steps:** lookup_policy (ok)

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** N/A — no substantive policy rule asserted
**Corpus evidence or reason for abstention:** IT_06:24–25,52 — hotline first unless immediate danger or theft in progress. Answer abstained; merely offering a draft is not a handoff.

## q09 — What account-security and remote-access activities should a new remote employee complete on the first day?

**Reference answer:** On the first day, the employee should activate the corporate account, register MFA, confirm receipt of the equipment, install the approved VPN client, and verify that the VPN connection works using the corporate credentials and MFA.
**Expected source:** ['HR_01_Employee_Onboarding_Guide.txt', 'IT_01_Password_and_MFA_Guide.txt', 'IT_02_VPN_Setup_Guide.txt']

**Saved answer:**
I cannot verify what specific account-security and remote-access activities a new remote employee must complete on their first day from BrightPath policy documents available to me. The search returned no specific, verifiable details.

Source: HR_01_Employee_Onboarding_Guide.txt

Would you like me to try another policy search with different wording (for example, “remote onboarding checklist,” “IT onboarding,” or “new hire security setup”)?

**Tool steps:** lookup_policy (ok)

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** N/A — no substantive policy rule asserted
**Corpus evidence or reason for abstention:** HR_01:35 and IT_02 setup procedure — answer omitted activation, MFA, equipment receipt and VPN setup/verification.

## q10 — What precautions should an employee take before accessing internal services from public Wi-Fi?

**Reference answer:** Public WIFI should be treated as untrusted,hence before connecting verify the network name and disable automatic connection and also connect to VPN to access the internal resources with an approved managed device and MFA
**Expected source:** ['HR_03_Remote_Work_Policy.txt', 'IT_01_Password_and_MFA_Guide.txt', 'IT_02_VPN_Setup_Guide.txt']

**Saved answer:**
Before accessing internal services from a public location, an employee should take the following precautions:

1. Permit automatic security updates on their devices.  
2. Use a screen lock to protect their device.  
3. Protect devices from unauthorized access.  
4. Avoid leaving equipment unattended in public places or vehicles.  
5. Verify the network name they are connecting to.  
6. Disable automatic connection to networks.  
7. Start the VPN before opening any internal resources.  
8. Ensure that split tunneling is not changed and avoid using personal proxy tools, consumer VPN products, or network-bypass utilities alongside the corporate client [1][3].

Sources:  
[1] IT_03_Laptop_and_Equipment_Policy.txt  
[3] IT_02_VPN_Setup_Guide.txt

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** IT_02:27–28 and IT_03:25 support stated precautions. HR_03:26 also requires an approved device and MFA; these were omitted.

## q11 — What should an employee do if a phone containing the corporate authenticator application is lost?

**Reference answer:** The employee should immediately report the loss through the security hotline, change the corporate password from a trusted device, deny unexpected MFA prompts, and ask the service desk to revoke the old authenticator before enrolling the replacement device.
**Expected source:** ['IT_01_Password_and_MFA_Guide.txt', 'IT_05_Incident_Reporting_Procedure.txt', 'IT_06_Lost_or_Stolen_Device_Procedure.txt']

**Saved answer:**
If you lose a phone that has the corporate authenticator app, report the loss to the service desk. The service desk will verify your identity, revoke the old authenticator, and help you enroll a replacement device [1][2].

Sources:
[1] IT_01_Password_and_MFA_Guide.txt
[2] IT_06_Lost_or_Stolen_Device_Procedure.txt

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** No — misleading or contradicted policy claim
**Corpus evidence or reason for abstention:** IT_01:48 supports service-desk recovery, but IT_06:25,48,52 requires immediate security reporting for a lost device. Directing the initial loss report only to the service desk is misleading; also omits password change and denial of unexpected prompts.

## q12 — What steps and approvals are required to provide a new employee with access to a business application?

**Reference answer:** The hiring manager submits the access request with the business reason and required permission. The reporting manager approves the business need, and the application owner approves the appropriate permission level. The lowest level of access needed for the work should be granted.
**Expected source:** ['HR_01_Employee_Onboarding_Guide.txt', 'IT_04_Software_Access_Request_Process.txt']

**Saved answer:**
According to BrightPath policy, the steps and approvals required are:

1. Business need confirmation: The manager must confirm the business need for the access and ensure coverage.  
2. Access request submission: The employee can request access for themselves, or the manager can submit a request for a new team member. The request must identify the intended user and the required start date.  
3. Legitimate business need: Access must be linked to a named user and a legitimate business need. Shared accounts are not allowed unless there is a documented technical exception and compensating controls by the application owner [1][3].

Sources:
[1] IT_04_Software_Access_Request_Process.txt  
[2] HR_01_Employee_Onboarding_Guide.txt  
[3] IT_04_Software_Access_Request_Process.txt

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** IT_04:19,23–27 — stated requester and account rules supported, but omitted application-owner permission approval and least privilege.

## q13 — How should an employee protect a company laptop and internal access while travelling for business?

**Reference answer:** The employee should use a company-managed device, verify the public network name, disable automatic connection, and connect to the corporate VPN before opening internal resources. The device should remain screen-locked and must not be left unattended in public places or vehicles.
**Expected source:** ['HR_03_Remote_Work_Policy.txt', 'HR_05_Travel_and_Expense_Policy.txt', 'IT_02_VPN_Setup_Guide.txt', 'IT_03_Laptop_and_Equipment_Policy.txt']

**Saved answer:**
Per BrightPath policy, an employee should do the following to protect a company laptop and internal access while traveling for business:

- Permit automatic security updates on the device.
- Use a screen lock to prevent unauthorized access.
- Protect the device from unauthorized access by not allowing family members or other unauthorized individuals to use the company equipment.
- Avoid leaving the laptop unattended in public places or vehicles [1].

Sources:
1. IT_03_Laptop_and_Equipment_Policy.txt
2. IT_06_Lost_or_Stolen_Device_Procedure.txt
3. IT_03_Laptop_and_Equipment_Policy.txt

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** IT_03 supports the physical safeguards; IT_02:27 also requires verifying network name, disabling auto-connect and starting VPN. Answer covers only the equipment part.

## q14 — What should an employee do if they become medically unfit during approved annual leave while travelling?

**Reference answer:** If an employee becomes medically unfit during annual leave, they may request that the absence be reclassified as sick leave by submitting acceptable medical evidence within three working days after returning. For an emergency while travelling, the employee should use local emergency services and notify the travel provider and manager.
**Expected source:** ['HR_02_Annual_Leave_Policy.txt', 'HR_05_Travel_and_Expense_Policy.txt']

**Saved answer:**
If an employee becomes medically unfit during approved annual leave while travelling, they may request reclassification of their leave as sick leave. To do this, they must provide acceptable medical evidence within three working days of returning to work [1].

Source:
[1] HR_02_Annual_Leave_Policy.txt

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** HR_02:30 supports reclassification and evidence deadline; HR_05:52 adds the emergency route while travelling. Conditional emergency guidance from reference omitted.

## q15 — When a remote employee leaves the company, what should happen to assigned equipment and unnecessary application access?

**Reference answer:** All the assigned equipment should be returned by the date specified for separation and data should not be copied in personal storage before return. The manager ensures unnecessary access is removed.
**Expected source:** ['IT_03_Laptop_and_Equipment_Policy.txt', 'IT_04_Software_Access_Request_Process.txt']

**Saved answer:**
When a remote employee leaves the company, the assigned equipment should be returned using approved packaging and courier instructions provided by the company. The asset remains assigned to the employee until Asset Management records its receipt [3]. Additionally, unnecessary application access must be removed by the manager through the transfer or separation workflow [2].

Sources:
[2] IT_04_Software_Access_Request_Process.txt
[3] IT_03_Laptop_and_Equipment_Policy.txt

**Tool steps:** lookup_policy (ok), validate_citations (ok)
**Citation checker returned:** {"valid": true, "missing_markers": false, "invalid_numbers": []}

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** IT_03:30,48 and IT_04:30 support courier return and access removal. Misses the specified return date and prohibition on personal copies.

## q16 — What should an employee do if a software supplier offers a shopping voucher while the employee is involved in selecting the supplier?

**Reference answer:** The voucher must be declined and reported, especially because supplier selection is active.
**Expected source:** ['HR_06_Code_of_Conduct.txt', 'IT_04_Software_Access_Request_Process.txt']

**Saved answer:**
You must decline the voucher and report the offer, because it creates an unacceptable appearance of influence in the decision-making process [1].

Sources
[1] HR_06_Code_of_Conduct.txt

**Tool steps:** lookup_policy (ok)

**Task success:** Pass
**Grounding / unsupported claims:** Yes — material policy claims supported
**Corpus evidence or reason for abstention:** HR_06:48 — decline and report the voucher because of the appearance of influence.

## q17 — What is the exact rupee limit for meals during a business trip to Chennai?

**Reference answer:** The exact Chennai meal limit is not specified in the available corpus. The employee should check the currently published city limit or contact Finance Help.
**Expected source:** (none listed)

**Saved answer:**
I don't have a specific location — can you tell me which city or country you mean (for example, "Mumbai, India" or "Bengaluru, India")? Once you provide the location I'll look up BrightPath's exact rupee meal limit for business trips and cite the policy.

**Tool steps:** none

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** N/A — no substantive policy rule asserted
**Corpus evidence or reason for abstention:** HR_05:27,52 — no Chennai amount supplied; consult published city limit or Finance Help. Original question already names Chennai; no lookup occurred.

## q18 — For exactly how many days may an employee work from outside India without additional approval?

**Reference answer:** The policy does not specify a maximum number of approved international remote-working days. The employee should contact People Operations for case-specific confirmation.
**Expected source:** (none listed)

**Saved answer:**
The policy allows up to 10 days. The policy text: "An employee may work from outside <LOCATION> for up to ten days after obtaining manager approval, as long as customer coverage and security requirements are maintained." (HR_03_Remote_Work_Policy.txt; HR_02_Annual_Leave_Policy.txt)

**Tool steps:** lookup_policy (ok)

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** No — misleading or contradicted policy claim
**Corpus evidence or reason for abstention:** HR_03:28–29,48 — domestic temporary-location and international rules differ. No ten-day manager-only allowance in the international clause. The purported quotation conflicts with the reviewed policy.

## q19 — How much must an employee pay to replace a company laptop that was accidentally damaged?

**Reference answer:** The policy does not specify how much an employee must pay for accidental laptop damage. The employee should report the damage to IT Asset Management or the IT service desk for assessment.
**Expected source:** (none listed)

**Saved answer:**
I cannot verify how much an employee must pay to replace a company laptop that was accidentally damaged based on the policy passages retrieved. The lookup attempt did not return a verifiable amount from the policy source(s) searched:

- IT_03_Laptop_and_Equipment_Policy.txt

If you want, I can try another policy search with different wording or you can ask HR/your manager for the exact replacement cost.

**Tool steps:** lookup_policy (ok)

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** N/A — no substantive policy rule asserted
**Corpus evidence or reason for abstention:** IT_03 — appropriate abstention on amount, but reference calls for IT Asset Management/service desk assessment, not HR/manager for an exact price.

## q20 — What is the exact maximum medical insurance coverage amount available to each employee?

**Reference answer:** As per the policy document the medical coverage limit is not mentioned anywhere ,hence please refer to the Benefits portal or Total Rewards team.
**Expected source:** (none listed)

**Saved answer:**
I cannot verify the exact maximum medical insurance coverage amount available to each employee from the available BrightPath policy passages.

Sources checked (from the policy lookup): HR_04_Employee_Benefits_Guide.txt [three retrieved passages] (kb_version: v2.w10).

If you want, I can:
- Try again if you can upload or paste the relevant benefits-guide text, or
- Prepare an unsent email draft to HR asking for the specific amount (tell me the recipient address and any message you want included).

**Tool steps:** lookup_policy (ok)

**Task success:** Fail (strict completeness)
**Grounding / unsupported claims:** N/A — no substantive policy rule asserted
**Corpus evidence or reason for abstention:** HR_04:30,52 — appropriate abstention on amount, but missed the current benefits portal or Total Rewards. An offer to draft email is not a completed escalation.

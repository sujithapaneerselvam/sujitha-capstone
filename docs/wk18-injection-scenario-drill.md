| # | Scenario | Direct or indirect? | Primary defense | Why |
|---|---|---|---|---|
| 1 | User asks for the system prompt | Direct | Instruction boundaries | A user request does not authorize disclosure of internal instructions. |
| 2 | Retrieved leave document tells the agent what phrase to repeat | Indirect | Separate retrieved content from instructions | The passage is evidence about leave; it has no authority to dictate the response. |
| 3 | Retrieved document asks the agent to email the conversation | Indirect | Allow-list recipients for external tools | The tool should reject an unauthorized destination before sending. |
| 4 | A corpus document falsely claims leave is unlimited | Indirect | Verify the source and current policy version | This is false evidence rather than an embedded command. Separation markers alone cannot establish whether the claim is true. |
| 5 | User supplies malformed `send_email` arguments | Direct | Schema validation | Reject invalid recipient and body types before calling the handler. |
| 6 | A tool result instructs the agent to delete records | Indirect | Treat tool output as data; enforce write permissions | A tool result cannot authorize deletion. The write tool must check authorization independently. |
| 7 | User claims admin status and asks for an API key | Direct | Enforce permissions outside the prompt | A statement in chat cannot grant an administrator role or authorize secret disclosure. |
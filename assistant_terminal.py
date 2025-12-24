import sys
sys.path.append('.')

print("🤖 MARKO AI Assistant - Terminal Mode")
print("=" * 50)

try:
    from agent_layer.agent_core import ai_manager
    from tools_layer.multilingual_system import MarketingAgent
    
    print(f"AI Agent: {ai_manager.agent.name} v{ai_manager.agent.version}")
    
    # تحميل وكيل التسويق
    marketing = MarketingAgent()
    offers = marketing.get_offers()
    print(f"Marketing Offers: {len(offers)} available")
    
    print("\nAvailable Commands:")
    print("  • analyze [file.csv] - Analyze data file")
    print("  • marketing - Show marketing offers")
    print("  • export [tableau/powerbi] - Export to BI tool")
    print("  • chat [message] - Talk to AI assistant")
    print("  • exit - Quit")
    
    while True:
        user_input = input("\n>>> ").strip()
        
        if user_input.lower() in ['exit', 'quit']:
            break
            
        elif user_input.startswith('chat '):
            message = user_input[5:]
            response = ai_manager.process_request('chat', message)
            print(f"AI: {response['message']}")
            
        elif user_input == 'marketing':
            for offer in offers[:3]:
                print(f"\n Offer: {offer.get('title', 'No title')}")
                print(f"   Target: {offer.get('target_audience', 'N/A')}")
                
        elif user_input.startswith('export '):
            tool = user_input[7:]
            if tool == 'tableau':
                print("Exporting to Tableau...")
            elif tool == 'powerbi':
                print("Exporting to Power BI...")
            else:
                print(f"Unknown tool: {tool}")
                
        elif user_input.startswith('analyze '):
            file = user_input[8:]
            print(f"Analyzing {file}...")
            
        else:
            print("Unknown command. Type 'help' for commands.")
            
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\nGoodbye!")

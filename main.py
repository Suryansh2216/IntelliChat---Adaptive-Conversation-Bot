import random
import json
import datetime

class IntelliChat:
    def __init__(self):
        print("IntelliChat System Initializing...")

        self.conversation_patterns={
            "greeting":{
                "triggers":["hello","hi","hey","good morning","good evening"],
                "responses":[
                    "Hello there! How can I help you today?",
                    "Hi! What would you like to talk about?",
                    "Hey! Great to see you here.",
                    "Good to meet you! What brings you here today?"
                ]
            },
            "question":{
                "triggers":["what","how","why","when","where","who"],
                "responses":[
                    "That's an interesting question. Let me think about that.",
                    "Great question! Here's what I think about that topic.",
                    "I'd be happy to help you understand that better.",
                    "Let me share my thoughts on that subject."
                ]
            },
            "help":{
                "triggers":["help","assist","support","guide"],
                "responses":[
                    "I'm here to help! What do you need assistance with?",
                    "Sure, I can guide you through that.",
                    "Let me assist you with that right away.",
                    "I'd be glad to support you with that."
                ]
            },
            "compliment":{
                "triggers":["good","great","awesome","excellent","amazing"],
                "responses":[
                    "Thank you! I appreciate your kind words.",
                    "That's very nice of you to say!",
                    "I'm glad you think so!",
                    "Your feedback means a lot to me."
                ]
            },
            "farewell":{
                "triggers":["bye","goodbye","see you","farewell","exit"],
                "responses":[
                    "Goodbye! It was great talking with you.",
                    "See you later! Have a wonderful day.",
                    "Take care! Come back anytime.",
                    "Farewell! Thanks for the conversation."
                ]
            }
        }

        self.personality_modes={
            "friendly":{"tone":"warm and welcoming","style":"casual and approachable"},
            "professional":{"tone":"formal and structured","style":"business-like and efficient"},
            "creative":{"tone":"imaginative and expressive","style":"artistic and thoughtful"},
            "helpful":{"tone":"supportive and encouraging","style":"patient and detailed"}
        }

        self.current_personality="friendly"
        self.conversation_history=[]
        self.user_preferences={}
        self.session_data={
            "start_time":datetime.datetime.now(),
            "message_count":0,
            "topics_discussed":[]
        }

        print("IntelliChat Ready for Conversation")

    def detect_intent(self,user_message):
        text=user_message.lower()
        best_match,highest_score="general",0

        for intent,data in self.conversation_patterns.items():
            score=sum(trigger in text for trigger in data["triggers"])
            if score>highest_score:
                highest_score, best_match=score,intent

        return best_match

    def generate_response(self,user_message):
        intent=self.detect_intent(user_message)

        if intent in self.conversation_patterns:
            base_response=random.choice(self.conversation_patterns[intent]["responses"])
        else:
            base_response=random.choice([
                "I understand what you're saying. Can you tell me more?",
                "That's interesting. I'd like to hear more about your thoughts.",
                "I see your point. What else would you like to discuss?",
                "Thanks for sharing that with me. What's on your mind?"
            ])

        response=self.apply_personality(base_response)

        self.conversation_history.append({
            "timestamp":datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user_input":user_message,
            "bot_response":response,
            "detected_intent":intent,
            "personality_used":self.current_personality
        })

        self.session_data["message_count"]+=1
        return response

    def apply_personality(self,base_response):
        if self.current_personality=="professional":
            return base_response if base_response.endswith(".") else base_response+"."
        elif self.current_personality=="creative" and random.random()>0.7:
            base_response+=random.choice([
                " I find that quite fascinating.",
                " There's something beautiful about that perspective.",
                " That sparks my imagination."
            ])
        elif self.current_personality=="helpful" and random.random()>0.6:
            base_response+=random.choice([
                " Let me know if you need more clarification.",
                " I'm here if you have any other questions.",
                " Feel free to ask me anything else."
            ])
        return base_response

    def change_personality(self,new_personality):
        if new_personality in self.personality_modes:
            self.current_personality=new_personality
            return f"Personality changed to {new_personality} mode"
        return f"Unknown personality. Available modes: {', '.join(self.personality_modes.keys())}"

    def save_conversation(self,filename="conversation_log.json"):
        try:
            with open(filename,"w") as file:
                json.dump({
                    "session_info":self.session_data,
                    "conversation_history":self.conversation_history,
                    "user_preferences":self.user_preferences
                },file,indent=2)
            return f"Conversation saved to {filename}"
        except Exception as e:
            return f"Error saving conversation: {e}"

    def get_conversation_stats(self):
        if not self.conversation_history:
            return "No conversations recorded yet"

        total=len(self.conversation_history)
        personalities=set(e["personality_used"] for e in self.conversation_history)
        intents=set(e["detected_intent"] for e in self.conversation_history)
        duration=datetime.datetime.now()-self.session_data["start_time"]
        minutes=duration.total_seconds()/60

        return f"""
Conversation Statistics:
Total Messages: {total}
Session Duration: {minutes:.1f} minutes
Personalities Used: {', '.join(personalities)}
Topics Covered: {', '.join(intents)}
Average Response Time: Instant
""".strip()

def main():
    print("="*50)
    print("INTELLICHAT - ADAPTIVE CONVERSATION BOT")
    print("="*50)
    print("Available Commands:")
    print("/personality <mode> - Change conversation style")
    print("/stats - View conversation statistics")
    print("/save - Save conversation history")
    print("/help - Show available commands")
    print("/quit - Exit the application")
    print("="*50)

    bot=IntelliChat()
    print(f"Current personality mode: {bot.current_personality}")
    print("Start typing to begin conversation...")

    while True:
        try:
            user_input=input(f"\n[{bot.current_personality.title()}] You: ").strip()
            if not user_input:
                continue

            if user_input.startswith("/"):
                cmd=user_input[1:].split()
                name=cmd[0].lower()

                if name=="quit":
                    print("Thank you for using IntelliChat. Goodbye!")
                    break
                elif name=="personality" and len(cmd)>1:
                    print(f"System: {bot.change_personality(cmd[1])}")
                elif name=="stats":
                    print(f"System: {bot.get_conversation_stats()}")
                elif name=="save":
                    print(f"System: {bot.save_conversation()}")
                elif name=="help":
                    print("Available Commands:")
                    print("/personality <mode> - Change conversation style")
                    print("/stats - View conversation statistics")
                    print("/save - Save conversation history")
                    print("/quit - Exit the application")
                else:
                    print("System: Unknown command. Type /help for available commands")
                continue

            print(f"[{bot.current_personality.title()}] IntelliChat: {bot.generate_response(user_input)}")

        except KeyboardInterrupt:
            print("\nThank you for using IntelliChat. Session ended.")
            break
        except Exception as e:
            print(f"System Error: {e}")

if __name__=="__main__":
    main()

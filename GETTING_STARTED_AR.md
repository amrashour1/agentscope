# دليل البدء السريع - AgentScope

## مرحباً بك في AgentScope! 👋

هذا الدليل سيساعدك على البدء مع AgentScope خطوة بخطوة.

## ما هو AgentScope؟

AgentScope هو إطار عمل مفتوح المصدر لبناء تطبيقات الوكلاء الذكيين باستخدام النماذج اللغوية الكبيرة. إنه:

- 🚀 **سهل الاستخدام**: مصمم ليكون بسيطاً للمبتدئين
- 💪 **قوي**: يوفر ميزات متقدمة للخبراء
- 🔧 **مرن**: يدعم نماذج وأدوات متعددة
- 🌐 **متعدد الوكلاء**: مصمم خصيصاً للوكلاء المتعددين

## التثبيت السريع

### 1. تأكد من إصدار Python

```bash
python --version
# يجب أن يكون 3.10 أو أحدث
```

### 2. ثبت AgentScope

```bash
pip install agentscope
```

### 3. إعداد مفتاح API

اختر أحد مقدمي الخدمة التاليين:

#### DashScope (Alibaba Cloud)
```bash
export DASHSCOPE_API_KEY="your_key_here"
```

#### OpenAI
```bash
export OPENAI_API_KEY="your_key_here"
```

## أول وكيل لك

إنشئ ملف `my_first_agent.py`:

```python
import asyncio
import os
from agentscope.agent import ReActAgent, UserAgent
from agentscope.model import DashScopeChatModel
from agentscope.formatter import DashScopeChatFormatter
from agentscope.memory import InMemoryMemory
from agentscope.tool import Toolkit, execute_python_code

async def main():
    # إنشاء مجموعة أدوات
    toolkit = Toolkit()
    toolkit.register_tool_function(execute_python_code)
    
    # إنشاء الوكيل
    agent = ReActAgent(
        name="مساعدي",
        sys_prompt="أنت مساعد ذكي مفيد.",
        model=DashScopeChatModel(
            model_name="qwen-max",
            api_key=os.environ["DASHSCOPE_API_KEY"],
            stream=True,
        ),
        formatter=DashScopeChatFormatter(),
        toolkit=toolkit,
        memory=InMemoryMemory(),
    )
    
    # إنشاء وكيل المستخدم
    user = UserAgent(name="المستخدم")
    
    # المحادثة
    msg = None
    print("مرحباً! اكتب رسالتك (أو 'exit' للخروج):")
    
    while True:
        msg = await user(msg)
        if msg.get_text_content() == "exit":
            break
        msg = await agent(msg)

if __name__ == "__main__":
    asyncio.run(main())
```

### تشغيل الوكيل

```bash
python my_first_agent.py
```

## أمثلة للتجربة

جرب هذه الأوامر مع وكيلك:

1. **حساب بسيط**:
   ```
   احسب مجموع الأرقام من 1 إلى 100
   ```

2. **كتابة كود**:
   ```
   اكتب كود Python لإيجاد الأرقام الأولية حتى 50
   ```

3. **حل مسألة**:
   ```
   إذا كان لدي 10 تفاحات وأعطيت 3 لصديقي، كم تفاحة ستبقى؟
   ```

## الخطوات التالية

### 🎯 استكشف الأمثلة
```bash
git clone https://github.com/agentscope-ai/agentscope.git
cd agentscope/examples
```

### 📚 تعلم المزيد
- [الوثائق الكاملة](https://doc.agentscope.io)
- [دليل الوكلاء المتعددين](https://doc.agentscope.io/tutorial/workflow_multiagent_conversation.html)
- [دليل الأدوات](https://doc.agentscope.io/tutorial/task_tool.html)

### 🛠️ أدوات متقدمة
- **AgentScope Studio**: واجهة رسومية للتطوير
  ```bash
  npm install -g @agentscope/studio
  as_studio
  ```

### 🤝 انضم للمجتمع
- [Discord](https://discord.gg/eYMpfnkG8h)
- [GitHub Issues](https://github.com/agentscope-ai/agentscope/issues)

## نصائح مهمة

✅ **أفضل الممارسات**:
- احفظ مفاتيح API في متغيرات البيئة
- استخدم المنسق المتوافق مع النموذج
- ابدأ بأمثلة بسيطة ثم تطور تدريجياً

❌ **أخطاء شائعة**:
- نسيان تعيين مفتاح API
- استخدام منسق غير متوافق مع النموذج
- عدم استخدام `await` مع الوكلاء

## الحصول على المساعدة

إذا واجهت مشاكل:

1. تحقق من [الأسئلة الشائعة](https://doc.agentscope.io/tutorial/faq.html)
2. ابحث في [GitHub Issues](https://github.com/agentscope-ai/agentscope/issues)
3. اسأل في [Discord](https://discord.gg/eYMpfnkG8h)

---

**مبروك! 🎉 أنت الآن جاهز لبناء وكلاء ذكيين مذهلين مع AgentScope!**
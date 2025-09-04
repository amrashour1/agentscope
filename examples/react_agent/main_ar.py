# -*- coding: utf-8 -*-
"""
مثال على وكيل ReAct مع تعليقات باللغة العربية
==================================================

هذا المثال يوضح كيفية إنشاء وكيل ReAct (Reasoning and Acting) باستخدام AgentScope.
الوكيل يمكنه التفكير والتصرف باستخدام أدوات مختلفة للمساعدة في المهام.
"""

import asyncio
import os

from agentscope.agent import ReActAgent, UserAgent
from agentscope.formatter import DashScopeChatFormatter
from agentscope.memory import InMemoryMemory
from agentscope.model import DashScopeChatModel
from agentscope.tool import (
    Toolkit,
    execute_shell_command,  # أداة تنفيذ أوامر shell
    execute_python_code,    # أداة تنفيذ كود Python
    view_text_file,         # أداة عرض الملفات النصية
)


async def main() -> None:
    """النقطة الرئيسية لمثال وكيل ReAct."""
    
    # إنشاء مجموعة أدوات وتسجيل الأدوات المتاحة
    toolkit = Toolkit()
    toolkit.register_tool_function(execute_shell_command)  # تسجيل أداة تنفيذ أوامر النظام
    toolkit.register_tool_function(execute_python_code)    # تسجيل أداة تنفيذ Python
    toolkit.register_tool_function(view_text_file)         # تسجيل أداة عرض الملفات

    # إنشاء وكيل ReAct مع الإعدادات المطلوبة
    agent = ReActAgent(
        name="Friday",  # اسم الوكيل
        sys_prompt="أنت مساعد مفيد يُدعى Friday. يمكنك مساعدة المستخدمين في مختلف المهام باستخدام الأدوات المتاحة لك.",
        model=DashScopeChatModel(
            api_key=os.environ.get("DASHSCOPE_API_KEY"),  # مفتاح API من متغيرات البيئة
            model_name="qwen-max",        # اسم النموذج
            enable_thinking=False,        # تعطيل وضع التفكير المرئي
            stream=True,                  # تمكين البث المباشر للردود
        ),
        formatter=DashScopeChatFormatter(),  # منسق الرسائل المتوافق مع DashScope
        toolkit=toolkit,                     # مجموعة الأدوات المسجلة
        memory=InMemoryMemory(),            # ذاكرة في الذاكرة لحفظ المحادثة
    )
    
    # إنشاء وكيل المستخدم للتفاعل
    user = UserAgent("User")

    print("مرحباً! أنا Friday، مساعدك الذكي.")
    print("يمكنني مساعدتك في:")
    print("- تنفيذ أوامر النظام")
    print("- كتابة وتنفيذ كود Python")
    print("- قراءة وعرض الملفات النصية")
    print("اكتب 'exit' للخروج.")
    print("-" * 50)

    # حلقة المحادثة الرئيسية
    msg = None
    while True:
        # المستخدم يدخل رسالة
        msg = await user(msg)
        
        # التحقق من رغبة المستخدم في الخروج
        if msg.get_text_content() == "exit":
            print("شكراً لاستخدام Friday! وداعاً 👋")
            break
            
        # الوكيل يرد على المستخدم
        msg = await agent(msg)


if __name__ == "__main__":
    # التحقق من وجود مفتاح API قبل التشغيل
    if not os.environ.get("DASHSCOPE_API_KEY"):
        print("خطأ: يرجى تعيين متغير البيئة DASHSCOPE_API_KEY")
        print("استخدم الأمر: export DASHSCOPE_API_KEY='your_api_key_here'")
        exit(1)
    
    # تشغيل البرنامج
    asyncio.run(main())
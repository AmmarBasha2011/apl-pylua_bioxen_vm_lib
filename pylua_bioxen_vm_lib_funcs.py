"""مولّد تلقائياً — مكتبة pylua_bioxen_vm_lib لـ APL.

مكتبة pylua_bioxen_vm_lib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylua_bioxen_vm_lib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLUA_BIOXEN_VM_LIB_FUNCS = {
    "بيلوا_بيوكسين_فم_ليب_إنشاء_فم": "pylua_bioxen_vm_lib.create_vm",
    "بيلوا_بيوكسين_فم_ليب_إنشاء_ماناجير": "pylua_bioxen_vm_lib.create_manager",
    "بيلوا_بيوكسين_فم_ليب_إنشاء_ينتيراكتيف_سيسيون": "pylua_bioxen_vm_lib.create_interactive_session",
    "بيلوا_بيوكسين_فم_ليب_إنشاء_ينتيراكتيف_ماناجير": "pylua_bioxen_vm_lib.create_interactive_manager",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_اقرأ_اوتبوت": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.read_output",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_بدء_لوا_سيسيون": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.start_lua_session",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_ديسكونيكت": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.disconnect",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_ريكونيكت": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.reconnect",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_سيند_ينبوت": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.send_input",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_كونيكت": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.connect",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_هل_كونيكتيد": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.is_connected",
    "بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_يكسيكوت_كوماند": "pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.execute_command",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير": "pylua_bioxen_vm_lib.vm_manager.VMCluster",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير_انتظار_كل": "pylua_bioxen_vm_lib.vm_manager.VMCluster.wait_all",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير_برودكاست": "pylua_bioxen_vm_lib.vm_manager.VMCluster.broadcast",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير_جلب_ستاتوس": "pylua_bioxen_vm_lib.vm_manager.VMCluster.get_status",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير_كلينوب": "pylua_bioxen_vm_lib.vm_manager.VMCluster.cleanup",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير": "pylua_bioxen_vm_lib.vm_manager.VMManager",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_إنشاء_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.create_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_إنشاء_فم_كلوستير": "pylua_bioxen_vm_lib.vm_manager.VMManager.create_vm_cluster",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_إنشاء_ينتيراكتيف_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.create_interactive_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_اتاتش_إلى_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.attach_to_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_احذف_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.remove_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_اقرأ_اوتبوت": "pylua_bioxen_vm_lib.vm_manager.VMManager.read_output",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_انتظار_فور_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.wait_for_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_انتظار_فور_كلوستير": "pylua_bioxen_vm_lib.vm_manager.VMManager.wait_for_cluster",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_بدء_ب_2_ب_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.start_p2p_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_بدء_سيرفير_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.start_server_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_بدء_كلينت_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.start_client_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_برودكاست_إلى_كلوستير": "pylua_bioxen_vm_lib.vm_manager.VMManager.broadcast_to_cluster",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_برودكاست_إلى_ينتيراكتيف_سيسيونس": "pylua_bioxen_vm_lib.vm_manager.VMManager.broadcast_to_interactive_sessions",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_بولك_إنشاء_ينتيراكتيف_كلوستير": "pylua_bioxen_vm_lib.vm_manager.VMManager.bulk_create_interactive_cluster",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_تيرمينات_فم_سيسيون": "pylua_bioxen_vm_lib.vm_manager.VMManager.terminate_vm_session",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_إحصاءات": "pylua_bioxen_vm_lib.vm_manager.VMManager.get_stats",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.get_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_فم_ستاتوس": "pylua_bioxen_vm_lib.vm_manager.VMManager.get_vm_status",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_فم_معلومات": "pylua_bioxen_vm_lib.vm_manager.VMManager.get_vm_info",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_كلوستير_ستاتوس": "pylua_bioxen_vm_lib.vm_manager.VMManager.get_cluster_status",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_ديتاتش_فروم_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.detach_from_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_سيتوب_ب_2_ب_كلوستير": "pylua_bioxen_vm_lib.vm_manager.VMManager.setup_p2p_cluster",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_سيند_ينبوت": "pylua_bioxen_vm_lib.vm_manager.VMManager.send_input",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_شوتدون_كل": "pylua_bioxen_vm_lib.vm_manager.VMManager.shutdown_all",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_قائمة_بيرسيستينت_فمس": "pylua_bioxen_vm_lib.vm_manager.VMManager.list_persistent_vms",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_قائمة_فمس": "pylua_bioxen_vm_lib.vm_manager.VMManager.list_vms",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_قائمة_ينتيراكتيف_سيسيونس": "pylua_bioxen_vm_lib.vm_manager.VMManager.list_interactive_sessions",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_كانسيل_فم": "pylua_bioxen_vm_lib.vm_manager.VMManager.cancel_vm",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_كلون_فم_سيسيون": "pylua_bioxen_vm_lib.vm_manager.VMManager.clone_vm_session",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_كلينوب_كلوستير": "pylua_bioxen_vm_lib.vm_manager.VMManager.cleanup_cluster",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_يكسيكوت_فم_اسينك": "pylua_bioxen_vm_lib.vm_manager.VMManager.execute_vm_async",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_يكسيكوت_فم_تزامن": "pylua_bioxen_vm_lib.vm_manager.VMManager.execute_vm_sync",
    "بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_يكسيكوت_ينتيراكتيف_كوماند": "pylua_bioxen_vm_lib.vm_manager.VMManager.execute_interactive_command",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت": "pylua_bioxen_vm_lib.xapi_client.XAPIClient",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_إنشاء_فم_فروم_تيمبلات": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.create_vm_from_template",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_إيقاف_فم": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.stop_vm",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_احذف_فم": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.delete_vm",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_اوثينتيكات": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.authenticate",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_بدء_فم": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.start_vm",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_جد_تيمبلات": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.find_template",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_جلب_فم_معلومات": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.get_vm_info",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_جلب_فم_نيتورك_معلومات": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.get_vm_network_info",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_ديسكونيكت": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.disconnect",
    "بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_قائمة_تيمبلاتيس": "pylua_bioxen_vm_lib.xapi_client.XAPIClient.list_templates",
    "بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM": "pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM",
    "بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_إيقاف": "pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.stop",
    "بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_اقرأ_اوتبوت": "pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.read_output",
    "بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_بدء": "pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.start",
    "بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_جلب_فم_معلومات": "pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.get_vm_info",
    "بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_سيند_ينبوت": "pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.send_input",
    "بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_يكسيكوت_نص": "pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.execute_string",
    "بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_ينستال_باكاج": "pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.install_package",
    "بيلوا_بيوكسين_فم_ليب_كلي_مين_مين": "pylua_bioxen_vm_lib.cli_main.main",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس": "pylua_bioxen_vm_lib.lua_process.LuaProcess",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_إيقاف": "pylua_bioxen_vm_lib.lua_process.LuaProcess.stop",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_إيقاف_ينتيراكتيف_سيسيون": "pylua_bioxen_vm_lib.lua_process.LuaProcess.stop_interactive_session",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_اقرأ_اوتبوت": "pylua_bioxen_vm_lib.lua_process.LuaProcess.read_output",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_بدء": "pylua_bioxen_vm_lib.lua_process.LuaProcess.start",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_بدء_ينتيراكتيف_سيسيون": "pylua_bioxen_vm_lib.lua_process.LuaProcess.start_interactive_session",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_تشيك_ينفيرونمينت_هيلث": "pylua_bioxen_vm_lib.lua_process.LuaProcess.check_environment_health",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_جلب_باكاج_ريكومينداتيونس": "pylua_bioxen_vm_lib.lua_process.LuaProcess.get_package_recommendations",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_جلب_كوراتور_مانيفيست": "pylua_bioxen_vm_lib.lua_process.LuaProcess.get_curator_manifest",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_جلب_ينستاليد_باكاجيس": "pylua_bioxen_vm_lib.lua_process.LuaProcess.get_installed_packages",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_سيتوب_باكاجيس": "pylua_bioxen_vm_lib.lua_process.LuaProcess.setup_packages",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_سيند_ينبوت": "pylua_bioxen_vm_lib.lua_process.LuaProcess.send_input",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_كلينوب": "pylua_bioxen_vm_lib.lua_process.LuaProcess.cleanup",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_هل_ينتيراكتيف_رونينج": "pylua_bioxen_vm_lib.lua_process.LuaProcess.is_interactive_running",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_يكسيكوت_تيمب_سكريبت": "pylua_bioxen_vm_lib.lua_process.LuaProcess.execute_temp_script",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_يكسيكوت_ملف": "pylua_bioxen_vm_lib.lua_process.LuaProcess.execute_file",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_يكسيكوت_نص": "pylua_bioxen_vm_lib.lua_process.LuaProcess.execute_string",
    "بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_ينستال_باكاج": "pylua_bioxen_vm_lib.lua_process.LuaProcess.install_package",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير": "pylua_bioxen_vm_lib.logger.VMLogger",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_بدء_بروجريس": "pylua_bioxen_vm_lib.logger.VMLogger.start_progress",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_تيميد_وبيراتيون": "pylua_bioxen_vm_lib.logger.VMLogger.timed_operation",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_جلب_بيرفورمانك_ميتريكس": "pylua_bioxen_vm_lib.logger.VMLogger.get_performance_metrics",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_جلب_ينستالاتيون_هيستوري": "pylua_bioxen_vm_lib.logger.VMLogger.get_installation_history",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_جلب_ينستانك": "pylua_bioxen_vm_lib.logger.VMLogger.get_instance",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_حدّث_بروجريس": "pylua_bioxen_vm_lib.logger.VMLogger.update_progress",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_خطأ": "pylua_bioxen_vm_lib.logger.VMLogger.error",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_ديبوج": "pylua_bioxen_vm_lib.logger.VMLogger.debug",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_سجل_ينستالاتيون": "pylua_bioxen_vm_lib.logger.VMLogger.log_installation",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_سوكسيس": "pylua_bioxen_vm_lib.logger.VMLogger.success",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_فيل_بروجريس": "pylua_bioxen_vm_lib.logger.VMLogger.fail_progress",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_كلينوب_ولد_لوجس": "pylua_bioxen_vm_lib.logger.VMLogger.cleanup_old_logs",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_معلومات": "pylua_bioxen_vm_lib.logger.VMLogger.info",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_وارنينج": "pylua_bioxen_vm_lib.logger.VMLogger.warning",
    "بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_يكسبورت_لوجس": "pylua_bioxen_vm_lib.logger.VMLogger.export_logs",
    "بيلوا_بيوكسين_فم_ليب_لوجير_بروجريس_تراكير": "pylua_bioxen_vm_lib.logger.ProgressTracker",
    "بيلوا_بيوكسين_فم_ليب_لوجير_جلب_لوجير": "pylua_bioxen_vm_lib.logger.get_logger",
    "بيلوا_بيوكسين_فم_ليب_لوجير_سجل_ينتري": "pylua_bioxen_vm_lib.logger.LogEntry",
    "بيلوا_بيوكسين_فم_ليب_لوجير_سيتوب_جلوبال_تسجيل": "pylua_bioxen_vm_lib.logger.setup_global_logging",
    "بيلوا_بيوكسين_فم_ليب_لوجير_ينتيجرات_ويث_كوراتور_لوجير": "pylua_bioxen_vm_lib.logger.integrate_with_curator_logger",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_فاليدات_بورت": "pylua_bioxen_vm_lib.networking.validate_port",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_فاليدات_هوست": "pylua_bioxen_vm_lib.networking.validate_host",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_لوا_سكريبت_تيمبلات": "pylua_bioxen_vm_lib.networking.LuaScriptTemplate",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_لوا_سكريبت_تيمبلات_سيمبل_يتشو_سيرفير": "pylua_bioxen_vm_lib.networking.LuaScriptTemplate.simple_echo_server",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_لوا_سكريبت_تيمبلات_هتب_كلينت_تيمبلات": "pylua_bioxen_vm_lib.networking.LuaScriptTemplate.http_client_template",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_لوا_سكريبت_تيمبلات_هيرتبيت_كلينت": "pylua_bioxen_vm_lib.networking.LuaScriptTemplate.heartbeat_client",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM": "pylua_bioxen_vm_lib.networking.NetworkedLuaVM",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_بدء_ب_2_ب": "pylua_bioxen_vm_lib.networking.NetworkedLuaVM.start_p2p",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_بدء_سيرفير": "pylua_bioxen_vm_lib.networking.NetworkedLuaVM.start_server",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_بدء_كلينت": "pylua_bioxen_vm_lib.networking.NetworkedLuaVM.start_client",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_تشيك_نيتوركينج_هيلث": "pylua_bioxen_vm_lib.networking.NetworkedLuaVM.check_networking_health",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_جلب_نيتوركينج_ريكومينداتيونس": "pylua_bioxen_vm_lib.networking.NetworkedLuaVM.get_networking_recommendations",
    "بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_سيتوب_نيتوركينج_باكاجيس": "pylua_bioxen_vm_lib.networking.NetworkedLuaVM.setup_networking_packages",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_باكاج": "pylua_bioxen_vm_lib.utils.curator.Package",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_بوتستراب_لوا_ينفيرونمينت": "pylua_bioxen_vm_lib.utils.curator.bootstrap_lua_environment",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_جلب_كوراتور": "pylua_bioxen_vm_lib.utils.curator.get_curator",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور": "pylua_bioxen_vm_lib.utils.curator.Curator",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_احذف_باكاج": "pylua_bioxen_vm_lib.utils.curator.Curator.remove_package",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_جلب_افيلابل_بروفيليس": "pylua_bioxen_vm_lib.utils.curator.Curator.get_available_profiles",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_جلب_ريكومينداتيونس": "pylua_bioxen_vm_lib.utils.curator.Curator.get_recommendations",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_جلب_لوا_ينف": "pylua_bioxen_vm_lib.utils.curator.Curator.get_lua_env",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_فيريفي_لوكال_باكاج_ينستالاتيون": "pylua_bioxen_vm_lib.utils.curator.Curator.verify_local_package_installation",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_قائمة_ينستاليد_باكاجيس": "pylua_bioxen_vm_lib.utils.curator.Curator.list_installed_packages",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_كلينوب_ورفانيد_باكاجيس": "pylua_bioxen_vm_lib.utils.curator.Curator.cleanup_orphaned_packages",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_كورات_ينفيرونمينت": "pylua_bioxen_vm_lib.utils.curator.Curator.curate_environment",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_هل_باكاج_ينستاليد": "pylua_bioxen_vm_lib.utils.curator.Curator.is_package_installed",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_هيلث_تشيك": "pylua_bioxen_vm_lib.utils.curator.Curator.health_check",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_ينستال_باكاج": "pylua_bioxen_vm_lib.utils.curator.Curator.install_package",
    "بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كويك_ينستال": "pylua_bioxen_vm_lib.utils.curator.quick_install",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_IO_ثريد_خطأ": "pylua_bioxen_vm_lib.exceptions.IOThreadError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_PTY_خطأ": "pylua_bioxen_vm_lib.exceptions.PTYError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_VM_كونيكتيون_خطأ": "pylua_bioxen_vm_lib.exceptions.VMConnectionError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_VM_ماناجير_خطأ": "pylua_bioxen_vm_lib.exceptions.VMManagerError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_VM_مهلة_خطأ": "pylua_bioxen_vm_lib.exceptions.VMTimeoutError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_XC_بنج_كونيكتيون_خطأ": "pylua_bioxen_vm_lib.exceptions.XCPngConnectionError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_اتاتش_خطأ": "pylua_bioxen_vm_lib.exceptions.AttachError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_بروسيس_ريجيستري_خطأ": "pylua_bioxen_vm_lib.exceptions.ProcessRegistryError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_ديتاتش_خطأ": "pylua_bioxen_vm_lib.exceptions.DetachError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_سكريبت_جينيراتيون_خطأ": "pylua_bioxen_vm_lib.exceptions.ScriptGenerationError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_سيسيون_الريدي_يكسيستس_خطأ": "pylua_bioxen_vm_lib.exceptions.SessionAlreadyExistsError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_سيسيون_حالة_خطأ": "pylua_bioxen_vm_lib.exceptions.SessionStateError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_سيسيون_نوت_فاوند_خطأ": "pylua_bioxen_vm_lib.exceptions.SessionNotFoundError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_لوا_VM_خطأ": "pylua_bioxen_vm_lib.exceptions.LuaVMError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_لوا_بروسيس_خطأ": "pylua_bioxen_vm_lib.exceptions.LuaProcessError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_لوا_سوكيت_نوت_فاوند_خطأ": "pylua_bioxen_vm_lib.exceptions.LuaSocketNotFoundError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_لوا_نوت_فاوند_خطأ": "pylua_bioxen_vm_lib.exceptions.LuaNotFoundError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_نيتوركينج_خطأ": "pylua_bioxen_vm_lib.exceptions.NetworkingError",
    "بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_ينتيراكتيف_سيسيون_خطأ": "pylua_bioxen_vm_lib.exceptions.InteractiveSessionError",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير": "pylua_bioxen_vm_lib.interactive_session.SessionManager",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_إنشاء_سيسيون": "pylua_bioxen_vm_lib.interactive_session.SessionManager.create_session",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_احذف_سيسيون": "pylua_bioxen_vm_lib.interactive_session.SessionManager.remove_session",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_تيرمينات_سيسيون": "pylua_bioxen_vm_lib.interactive_session.SessionManager.terminate_session",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_جلب_سيسيون": "pylua_bioxen_vm_lib.interactive_session.SessionManager.get_session",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_قائمة_سيسيونس": "pylua_bioxen_vm_lib.interactive_session.SessionManager.list_sessions",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_كلينوب_كل": "pylua_bioxen_vm_lib.interactive_session.SessionManager.cleanup_all",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_اتاتش": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.attach",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_اقرأ_اوتبوت": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.read_output",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_بدء": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.start",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_تيرمينات": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.terminate",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_ديتاتش": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.detach",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_سيند_كوماند": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.send_command",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_هل_اتاتشيد": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.is_attached",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_هل_رونينج": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.is_running",
    "بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_يكسيكوت_اند_انتظار": "pylua_bioxen_vm_lib.interactive_session.InteractiveSession.execute_and_wait",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير": "pylua_bioxen_vm_lib.env.EnvironmentManager",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_إنشاء_ينف_سوماري": "pylua_bioxen_vm_lib.env.EnvironmentManager.create_env_summary",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_تشيك_باكاج_افيلابيليتي": "pylua_bioxen_vm_lib.env.EnvironmentManager.check_package_availability",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_بروفيل_معلومات": "pylua_bioxen_vm_lib.env.EnvironmentManager.get_profile_info",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_ريكومينديد_باكاجيس": "pylua_bioxen_vm_lib.env.EnvironmentManager.get_recommended_packages",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_سيستيم_معلومات": "pylua_bioxen_vm_lib.env.EnvironmentManager.get_system_info",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_كروس_بلاتفورم_مسار": "pylua_bioxen_vm_lib.env.EnvironmentManager.get_cross_platform_path",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_لوا_باثس": "pylua_bioxen_vm_lib.env.EnvironmentManager.get_lua_paths",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_ينفيرونمينت_فاريابليس": "pylua_bioxen_vm_lib.env.EnvironmentManager.get_environment_variables",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_ريسيت_إعداد": "pylua_bioxen_vm_lib.env.EnvironmentManager.reset_config",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_ساف_إعداد": "pylua_bioxen_vm_lib.env.EnvironmentManager.save_config",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_سيتوب_ينفيرونمينت_فاريابليس": "pylua_bioxen_vm_lib.env.EnvironmentManager.setup_environment_variables",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_ضبط_بروفيل": "pylua_bioxen_vm_lib.env.EnvironmentManager.set_profile",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_فاليدات_ينفيرونمينت": "pylua_bioxen_vm_lib.env.EnvironmentManager.validate_environment",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_قائمة_افيلابل_بروفيليس": "pylua_bioxen_vm_lib.env.EnvironmentManager.list_available_profiles",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_هل_برودوكتيون_نمط": "pylua_bioxen_vm_lib.env.EnvironmentManager.is_production_mode",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_هل_ديفيلوبمينت_نمط": "pylua_bioxen_vm_lib.env.EnvironmentManager.is_development_mode",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_هل_نيتوركينج_ينابليد": "pylua_bioxen_vm_lib.env.EnvironmentManager.is_networking_enabled",
    "بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_ينستال_بروفيل_باكاجيس": "pylua_bioxen_vm_lib.env.EnvironmentManager.install_profile_packages",
}

PYLUA_BIOXEN_VM_LIB_CONSTS = {
}

IMPORT_MODULES = ['pylua_bioxen_vm_lib', 'pylua_bioxen_vm_lib.cli_main', 'pylua_bioxen_vm_lib.env', 'pylua_bioxen_vm_lib.exceptions', 'pylua_bioxen_vm_lib.interactive_session', 'pylua_bioxen_vm_lib.logger', 'pylua_bioxen_vm_lib.lua_process', 'pylua_bioxen_vm_lib.networking', 'pylua_bioxen_vm_lib.ssh_session', 'pylua_bioxen_vm_lib.utils.curator', 'pylua_bioxen_vm_lib.vm_manager', 'pylua_bioxen_vm_lib.xapi_client', 'pylua_bioxen_vm_lib.xcp_ng_integration']
IMPORT_CHECK = r"(?<![\w.])(?:pylua_bioxen_vm_lib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLUA_BIOXEN_VM_LIB_HELP = [
    "# pylua_bioxen_vm_lib - مكتبة pylua_bioxen_vm_lib للغة APL",
]

_PYLUA_BIOXEN_VM_LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylua_bioxen_vm_lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLUA_BIOXEN_VM_LIB_CONSTS:
        return PYLUA_BIOXEN_VM_LIB_CONSTS[word]
    if word in PYLUA_BIOXEN_VM_LIB_FUNCS:
        return PYLUA_BIOXEN_VM_LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLUA_BIOXEN_VM_LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLUA_BIOXEN_VM_LIB_TOKEN.sub(_pylua_bioxen_vm_lib_replace, text)

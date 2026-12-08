# مكتبة pylua_bioxen_vm_lib للغة APL

مكتبة pylua_bioxen_vm_lib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pylua_bioxen_vm_lib`.

## التثبيت

```
عمار مكتبة تحميل pylua_bioxen_vm_lib
```

أو من داخل مشروعك:

```apl
استورد pylua_bioxen_vm_lib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pylua_bioxen_vm_lib`، فلازم تكون متسطبة:

```
pip install pylua_bioxen_vm_lib
```

## الكلمات اللي بتضيفها

**195 عنصراً عربياً** (الدوال: 195، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلوا_بيوكسين_فم_ليب_إنشاء_فم` | `pylua_bioxen_vm_lib.create_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_إنشاء_ماناجير` | `pylua_bioxen_vm_lib.create_manager` | دالة |
| `بيلوا_بيوكسين_فم_ليب_إنشاء_ينتيراكتيف_سيسيون` | `pylua_bioxen_vm_lib.create_interactive_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_إنشاء_ينتيراكتيف_ماناجير` | `pylua_bioxen_vm_lib.create_interactive_manager` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_اقرأ_اوتبوت` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.read_output` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_بدء_لوا_سيسيون` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.start_lua_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_ديسكونيكت` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.disconnect` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_ريكونيكت` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.reconnect` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_سيند_ينبوت` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.send_input` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_كونيكت` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.connect` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_هل_كونيكتيد` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.is_connected` | دالة |
| `بيلوا_بيوكسين_فم_ليب_سش_سيسيون_SSH_سيسيون_ماناجير_يكسيكوت_كوماند` | `pylua_bioxen_vm_lib.ssh_session.SSHSessionManager.execute_command` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير` | `pylua_bioxen_vm_lib.vm_manager.VMCluster` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير_انتظار_كل` | `pylua_bioxen_vm_lib.vm_manager.VMCluster.wait_all` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير_برودكاست` | `pylua_bioxen_vm_lib.vm_manager.VMCluster.broadcast` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير_جلب_ستاتوس` | `pylua_bioxen_vm_lib.vm_manager.VMCluster.get_status` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_كلوستير_كلينوب` | `pylua_bioxen_vm_lib.vm_manager.VMCluster.cleanup` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير` | `pylua_bioxen_vm_lib.vm_manager.VMManager` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_إنشاء_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.create_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_إنشاء_فم_كلوستير` | `pylua_bioxen_vm_lib.vm_manager.VMManager.create_vm_cluster` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_إنشاء_ينتيراكتيف_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.create_interactive_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_اتاتش_إلى_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.attach_to_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_احذف_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.remove_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_اقرأ_اوتبوت` | `pylua_bioxen_vm_lib.vm_manager.VMManager.read_output` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_انتظار_فور_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.wait_for_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_انتظار_فور_كلوستير` | `pylua_bioxen_vm_lib.vm_manager.VMManager.wait_for_cluster` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_بدء_ب_2_ب_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.start_p2p_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_بدء_سيرفير_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.start_server_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_بدء_كلينت_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.start_client_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_برودكاست_إلى_كلوستير` | `pylua_bioxen_vm_lib.vm_manager.VMManager.broadcast_to_cluster` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_برودكاست_إلى_ينتيراكتيف_سيسيونس` | `pylua_bioxen_vm_lib.vm_manager.VMManager.broadcast_to_interactive_sessions` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_بولك_إنشاء_ينتيراكتيف_كلوستير` | `pylua_bioxen_vm_lib.vm_manager.VMManager.bulk_create_interactive_cluster` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_تيرمينات_فم_سيسيون` | `pylua_bioxen_vm_lib.vm_manager.VMManager.terminate_vm_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_إحصاءات` | `pylua_bioxen_vm_lib.vm_manager.VMManager.get_stats` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.get_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_فم_ستاتوس` | `pylua_bioxen_vm_lib.vm_manager.VMManager.get_vm_status` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_فم_معلومات` | `pylua_bioxen_vm_lib.vm_manager.VMManager.get_vm_info` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_جلب_كلوستير_ستاتوس` | `pylua_bioxen_vm_lib.vm_manager.VMManager.get_cluster_status` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_ديتاتش_فروم_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.detach_from_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_سيتوب_ب_2_ب_كلوستير` | `pylua_bioxen_vm_lib.vm_manager.VMManager.setup_p2p_cluster` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_سيند_ينبوت` | `pylua_bioxen_vm_lib.vm_manager.VMManager.send_input` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_شوتدون_كل` | `pylua_bioxen_vm_lib.vm_manager.VMManager.shutdown_all` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_قائمة_بيرسيستينت_فمس` | `pylua_bioxen_vm_lib.vm_manager.VMManager.list_persistent_vms` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_قائمة_فمس` | `pylua_bioxen_vm_lib.vm_manager.VMManager.list_vms` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_قائمة_ينتيراكتيف_سيسيونس` | `pylua_bioxen_vm_lib.vm_manager.VMManager.list_interactive_sessions` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_كانسيل_فم` | `pylua_bioxen_vm_lib.vm_manager.VMManager.cancel_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_كلون_فم_سيسيون` | `pylua_bioxen_vm_lib.vm_manager.VMManager.clone_vm_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_كلينوب_كلوستير` | `pylua_bioxen_vm_lib.vm_manager.VMManager.cleanup_cluster` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_يكسيكوت_فم_اسينك` | `pylua_bioxen_vm_lib.vm_manager.VMManager.execute_vm_async` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_يكسيكوت_فم_تزامن` | `pylua_bioxen_vm_lib.vm_manager.VMManager.execute_vm_sync` | دالة |
| `بيلوا_بيوكسين_فم_ليب_فم_ماناجير_VM_ماناجير_يكسيكوت_ينتيراكتيف_كوماند` | `pylua_bioxen_vm_lib.vm_manager.VMManager.execute_interactive_command` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_إنشاء_فم_فروم_تيمبلات` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.create_vm_from_template` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_إيقاف_فم` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.stop_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_احذف_فم` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.delete_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_اوثينتيكات` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.authenticate` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_بدء_فم` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.start_vm` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_جد_تيمبلات` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.find_template` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_جلب_فم_معلومات` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.get_vm_info` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_جلب_فم_نيتورك_معلومات` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.get_vm_network_info` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_ديسكونيكت` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.disconnect` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسابي_كلينت_XAPI_كلينت_قائمة_تيمبلاتيس` | `pylua_bioxen_vm_lib.xapi_client.XAPIClient.list_templates` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM` | `pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_إيقاف` | `pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.stop` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_اقرأ_اوتبوت` | `pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.read_output` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_بدء` | `pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.start` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_جلب_فم_معلومات` | `pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.get_vm_info` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_سيند_ينبوت` | `pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.send_input` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_يكسيكوت_نص` | `pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.execute_string` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كسكب_نج_ينتيجراتيون_XC_بنج_VM_ينستال_باكاج` | `pylua_bioxen_vm_lib.xcp_ng_integration.XCPngVM.install_package` | دالة |
| `بيلوا_بيوكسين_فم_ليب_كلي_مين_مين` | `pylua_bioxen_vm_lib.cli_main.main` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس` | `pylua_bioxen_vm_lib.lua_process.LuaProcess` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_إيقاف` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.stop` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_إيقاف_ينتيراكتيف_سيسيون` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.stop_interactive_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_اقرأ_اوتبوت` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.read_output` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_بدء` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.start` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_بدء_ينتيراكتيف_سيسيون` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.start_interactive_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_تشيك_ينفيرونمينت_هيلث` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.check_environment_health` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_جلب_باكاج_ريكومينداتيونس` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.get_package_recommendations` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_جلب_كوراتور_مانيفيست` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.get_curator_manifest` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_جلب_ينستاليد_باكاجيس` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.get_installed_packages` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_سيتوب_باكاجيس` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.setup_packages` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_سيند_ينبوت` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.send_input` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_كلينوب` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.cleanup` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_هل_ينتيراكتيف_رونينج` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.is_interactive_running` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_يكسيكوت_تيمب_سكريبت` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.execute_temp_script` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_يكسيكوت_ملف` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.execute_file` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_يكسيكوت_نص` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.execute_string` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوا_بروسيس_لوا_بروسيس_ينستال_باكاج` | `pylua_bioxen_vm_lib.lua_process.LuaProcess.install_package` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير` | `pylua_bioxen_vm_lib.logger.VMLogger` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_بدء_بروجريس` | `pylua_bioxen_vm_lib.logger.VMLogger.start_progress` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_تيميد_وبيراتيون` | `pylua_bioxen_vm_lib.logger.VMLogger.timed_operation` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_جلب_بيرفورمانك_ميتريكس` | `pylua_bioxen_vm_lib.logger.VMLogger.get_performance_metrics` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_جلب_ينستالاتيون_هيستوري` | `pylua_bioxen_vm_lib.logger.VMLogger.get_installation_history` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_جلب_ينستانك` | `pylua_bioxen_vm_lib.logger.VMLogger.get_instance` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_حدّث_بروجريس` | `pylua_bioxen_vm_lib.logger.VMLogger.update_progress` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_خطأ` | `pylua_bioxen_vm_lib.logger.VMLogger.error` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_ديبوج` | `pylua_bioxen_vm_lib.logger.VMLogger.debug` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_سجل_ينستالاتيون` | `pylua_bioxen_vm_lib.logger.VMLogger.log_installation` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_سوكسيس` | `pylua_bioxen_vm_lib.logger.VMLogger.success` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_فيل_بروجريس` | `pylua_bioxen_vm_lib.logger.VMLogger.fail_progress` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_كلينوب_ولد_لوجس` | `pylua_bioxen_vm_lib.logger.VMLogger.cleanup_old_logs` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_معلومات` | `pylua_bioxen_vm_lib.logger.VMLogger.info` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_وارنينج` | `pylua_bioxen_vm_lib.logger.VMLogger.warning` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_VM_لوجير_يكسبورت_لوجس` | `pylua_bioxen_vm_lib.logger.VMLogger.export_logs` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_بروجريس_تراكير` | `pylua_bioxen_vm_lib.logger.ProgressTracker` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_جلب_لوجير` | `pylua_bioxen_vm_lib.logger.get_logger` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_سجل_ينتري` | `pylua_bioxen_vm_lib.logger.LogEntry` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_سيتوب_جلوبال_تسجيل` | `pylua_bioxen_vm_lib.logger.setup_global_logging` | دالة |
| `بيلوا_بيوكسين_فم_ليب_لوجير_ينتيجرات_ويث_كوراتور_لوجير` | `pylua_bioxen_vm_lib.logger.integrate_with_curator_logger` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_فاليدات_بورت` | `pylua_bioxen_vm_lib.networking.validate_port` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_فاليدات_هوست` | `pylua_bioxen_vm_lib.networking.validate_host` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_لوا_سكريبت_تيمبلات` | `pylua_bioxen_vm_lib.networking.LuaScriptTemplate` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_لوا_سكريبت_تيمبلات_سيمبل_يتشو_سيرفير` | `pylua_bioxen_vm_lib.networking.LuaScriptTemplate.simple_echo_server` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_لوا_سكريبت_تيمبلات_هتب_كلينت_تيمبلات` | `pylua_bioxen_vm_lib.networking.LuaScriptTemplate.http_client_template` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_لوا_سكريبت_تيمبلات_هيرتبيت_كلينت` | `pylua_bioxen_vm_lib.networking.LuaScriptTemplate.heartbeat_client` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM` | `pylua_bioxen_vm_lib.networking.NetworkedLuaVM` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_بدء_ب_2_ب` | `pylua_bioxen_vm_lib.networking.NetworkedLuaVM.start_p2p` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_بدء_سيرفير` | `pylua_bioxen_vm_lib.networking.NetworkedLuaVM.start_server` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_بدء_كلينت` | `pylua_bioxen_vm_lib.networking.NetworkedLuaVM.start_client` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_تشيك_نيتوركينج_هيلث` | `pylua_bioxen_vm_lib.networking.NetworkedLuaVM.check_networking_health` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_جلب_نيتوركينج_ريكومينداتيونس` | `pylua_bioxen_vm_lib.networking.NetworkedLuaVM.get_networking_recommendations` | دالة |
| `بيلوا_بيوكسين_فم_ليب_نيتوركينج_نيتوركيد_لوا_VM_سيتوب_نيتوركينج_باكاجيس` | `pylua_bioxen_vm_lib.networking.NetworkedLuaVM.setup_networking_packages` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_باكاج` | `pylua_bioxen_vm_lib.utils.curator.Package` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_بوتستراب_لوا_ينفيرونمينت` | `pylua_bioxen_vm_lib.utils.curator.bootstrap_lua_environment` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_جلب_كوراتور` | `pylua_bioxen_vm_lib.utils.curator.get_curator` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور` | `pylua_bioxen_vm_lib.utils.curator.Curator` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_احذف_باكاج` | `pylua_bioxen_vm_lib.utils.curator.Curator.remove_package` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_جلب_افيلابل_بروفيليس` | `pylua_bioxen_vm_lib.utils.curator.Curator.get_available_profiles` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_جلب_ريكومينداتيونس` | `pylua_bioxen_vm_lib.utils.curator.Curator.get_recommendations` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_جلب_لوا_ينف` | `pylua_bioxen_vm_lib.utils.curator.Curator.get_lua_env` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_فيريفي_لوكال_باكاج_ينستالاتيون` | `pylua_bioxen_vm_lib.utils.curator.Curator.verify_local_package_installation` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_قائمة_ينستاليد_باكاجيس` | `pylua_bioxen_vm_lib.utils.curator.Curator.list_installed_packages` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_كلينوب_ورفانيد_باكاجيس` | `pylua_bioxen_vm_lib.utils.curator.Curator.cleanup_orphaned_packages` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_كورات_ينفيرونمينت` | `pylua_bioxen_vm_lib.utils.curator.Curator.curate_environment` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_هل_باكاج_ينستاليد` | `pylua_bioxen_vm_lib.utils.curator.Curator.is_package_installed` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_هيلث_تشيك` | `pylua_bioxen_vm_lib.utils.curator.Curator.health_check` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كوراتور_ينستال_باكاج` | `pylua_bioxen_vm_lib.utils.curator.Curator.install_package` | دالة |
| `بيلوا_بيوكسين_فم_ليب_وتيلس_كوراتور_كويك_ينستال` | `pylua_bioxen_vm_lib.utils.curator.quick_install` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_IO_ثريد_خطأ` | `pylua_bioxen_vm_lib.exceptions.IOThreadError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_PTY_خطأ` | `pylua_bioxen_vm_lib.exceptions.PTYError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_VM_كونيكتيون_خطأ` | `pylua_bioxen_vm_lib.exceptions.VMConnectionError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_VM_ماناجير_خطأ` | `pylua_bioxen_vm_lib.exceptions.VMManagerError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_VM_مهلة_خطأ` | `pylua_bioxen_vm_lib.exceptions.VMTimeoutError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_XC_بنج_كونيكتيون_خطأ` | `pylua_bioxen_vm_lib.exceptions.XCPngConnectionError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_اتاتش_خطأ` | `pylua_bioxen_vm_lib.exceptions.AttachError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_بروسيس_ريجيستري_خطأ` | `pylua_bioxen_vm_lib.exceptions.ProcessRegistryError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_ديتاتش_خطأ` | `pylua_bioxen_vm_lib.exceptions.DetachError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_سكريبت_جينيراتيون_خطأ` | `pylua_bioxen_vm_lib.exceptions.ScriptGenerationError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_سيسيون_الريدي_يكسيستس_خطأ` | `pylua_bioxen_vm_lib.exceptions.SessionAlreadyExistsError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_سيسيون_حالة_خطأ` | `pylua_bioxen_vm_lib.exceptions.SessionStateError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_سيسيون_نوت_فاوند_خطأ` | `pylua_bioxen_vm_lib.exceptions.SessionNotFoundError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_لوا_VM_خطأ` | `pylua_bioxen_vm_lib.exceptions.LuaVMError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_لوا_بروسيس_خطأ` | `pylua_bioxen_vm_lib.exceptions.LuaProcessError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_لوا_سوكيت_نوت_فاوند_خطأ` | `pylua_bioxen_vm_lib.exceptions.LuaSocketNotFoundError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_لوا_نوت_فاوند_خطأ` | `pylua_bioxen_vm_lib.exceptions.LuaNotFoundError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_نيتوركينج_خطأ` | `pylua_bioxen_vm_lib.exceptions.NetworkingError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_يكسيبتيونس_ينتيراكتيف_سيسيون_خطأ` | `pylua_bioxen_vm_lib.exceptions.InteractiveSessionError` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير` | `pylua_bioxen_vm_lib.interactive_session.SessionManager` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_إنشاء_سيسيون` | `pylua_bioxen_vm_lib.interactive_session.SessionManager.create_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_احذف_سيسيون` | `pylua_bioxen_vm_lib.interactive_session.SessionManager.remove_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_تيرمينات_سيسيون` | `pylua_bioxen_vm_lib.interactive_session.SessionManager.terminate_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_جلب_سيسيون` | `pylua_bioxen_vm_lib.interactive_session.SessionManager.get_session` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_قائمة_سيسيونس` | `pylua_bioxen_vm_lib.interactive_session.SessionManager.list_sessions` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_سيسيون_ماناجير_كلينوب_كل` | `pylua_bioxen_vm_lib.interactive_session.SessionManager.cleanup_all` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_اتاتش` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.attach` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_اقرأ_اوتبوت` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.read_output` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_بدء` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.start` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_تيرمينات` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.terminate` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_ديتاتش` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.detach` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_سيند_كوماند` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.send_command` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_هل_اتاتشيد` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.is_attached` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_هل_رونينج` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.is_running` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينتيراكتيف_سيسيون_ينتيراكتيف_سيسيون_يكسيكوت_اند_انتظار` | `pylua_bioxen_vm_lib.interactive_session.InteractiveSession.execute_and_wait` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير` | `pylua_bioxen_vm_lib.env.EnvironmentManager` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_إنشاء_ينف_سوماري` | `pylua_bioxen_vm_lib.env.EnvironmentManager.create_env_summary` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_تشيك_باكاج_افيلابيليتي` | `pylua_bioxen_vm_lib.env.EnvironmentManager.check_package_availability` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_بروفيل_معلومات` | `pylua_bioxen_vm_lib.env.EnvironmentManager.get_profile_info` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_ريكومينديد_باكاجيس` | `pylua_bioxen_vm_lib.env.EnvironmentManager.get_recommended_packages` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_سيستيم_معلومات` | `pylua_bioxen_vm_lib.env.EnvironmentManager.get_system_info` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_كروس_بلاتفورم_مسار` | `pylua_bioxen_vm_lib.env.EnvironmentManager.get_cross_platform_path` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_لوا_باثس` | `pylua_bioxen_vm_lib.env.EnvironmentManager.get_lua_paths` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_جلب_ينفيرونمينت_فاريابليس` | `pylua_bioxen_vm_lib.env.EnvironmentManager.get_environment_variables` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_ريسيت_إعداد` | `pylua_bioxen_vm_lib.env.EnvironmentManager.reset_config` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_ساف_إعداد` | `pylua_bioxen_vm_lib.env.EnvironmentManager.save_config` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_سيتوب_ينفيرونمينت_فاريابليس` | `pylua_bioxen_vm_lib.env.EnvironmentManager.setup_environment_variables` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_ضبط_بروفيل` | `pylua_bioxen_vm_lib.env.EnvironmentManager.set_profile` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_فاليدات_ينفيرونمينت` | `pylua_bioxen_vm_lib.env.EnvironmentManager.validate_environment` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_قائمة_افيلابل_بروفيليس` | `pylua_bioxen_vm_lib.env.EnvironmentManager.list_available_profiles` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_هل_برودوكتيون_نمط` | `pylua_bioxen_vm_lib.env.EnvironmentManager.is_production_mode` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_هل_ديفيلوبمينت_نمط` | `pylua_bioxen_vm_lib.env.EnvironmentManager.is_development_mode` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_هل_نيتوركينج_ينابليد` | `pylua_bioxen_vm_lib.env.EnvironmentManager.is_networking_enabled` | دالة |
| `بيلوا_بيوكسين_فم_ليب_ينف_ينفيرونمينت_ماناجير_ينستال_بروفيل_باكاجيس` | `pylua_bioxen_vm_lib.env.EnvironmentManager.install_profile_packages` | دالة |

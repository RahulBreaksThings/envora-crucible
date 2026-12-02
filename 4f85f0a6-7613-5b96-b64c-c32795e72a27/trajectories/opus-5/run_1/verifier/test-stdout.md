[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: bump-allowed (no pristine go.mod at /opt/pristine/workspace/vertx-grpc/go.mod; only go.work* is inadmissible)
[outcome] [apply] agent patch applied to the clean checkout
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Build Order:
[INFO] 
[INFO] vertx-grpc-aggregator                                              [pom]
[INFO] vertx-grpc-common                                                  [jar]
[INFO] vertx-grpc-server                                                  [jar]
[INFO] vertx-grpc-client                                                  [jar]
[INFO] vertx-grpc-eventbus                                                [jar]
[INFO] 
[INFO] -------------------< io.vertx:vertx-grpc-aggregator >-------------------
[INFO] Building vertx-grpc-aggregator 5.2.0-SNAPSHOT                      [1/5]
[INFO]   from pom.xml
[INFO] --------------------------------[ pom ]---------------------------------
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-common >---------------------
[INFO] Building vertx-grpc-common 5.2.0-SNAPSHOT                          [2/5]
[INFO]   from vertx-grpc-common/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-common ---
[INFO] Copying 1 resource from src/main/resources to target/classes
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed source code.
[INFO] Compiling 49 source files with javac [debug release 11 module-path] to target/classes
[INFO] Loaded data_object_converters code generator
[WARNING] The following options were not recognized by any processor: '[maven.artifactId, docgen.source, docgen.output, maven.version, maven.groupId]'
[INFO] /workspace/vertx-grpc/vertx-grpc-common/src/main/java/io/vertx/grpc/common/impl/Utils.java: /workspace/vertx-grpc/vertx-grpc-common/src/main/java/io/vertx/grpc/common/impl/Utils.java uses or overrides a deprecated API.
[INFO] /workspace/vertx-grpc/vertx-grpc-common/src/main/java/io/vertx/grpc/common/impl/Utils.java: Recompile with -Xlint:deprecation for details.
[INFO] /workspace/vertx-grpc/vertx-grpc-common/src/main/java/io/vertx/grpc/common/GrpcMessageDecoder.java: Some input files use unchecked or unsafe operations.
[INFO] /workspace/vertx-grpc/vertx-grpc-common/src/main/java/io/vertx/grpc/common/GrpcMessageDecoder.java: Recompile with -Xlint:unchecked for details.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-common ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-common/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] All sources will be compiled, as no previous build data was detected
[INFO] Generating source code from 1 proto source file and 0 descriptor files (discovered a total of 1 proto source file and 0 descriptor files)
[INFO] Invoking protoc (enable debug logs for more details)
[INFO] protoc (pid 143) returned exit code 0 (success) after 8ms
[INFO] PROTOC SUCCEEDED: Protoc invocation succeeded.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-common ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-common/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed dependency.
[INFO] Compiling 14 source files with javac [debug release 11 module-path] to target/test-classes
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-common ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-server >---------------------
[INFO] Building vertx-grpc-server 5.2.0-SNAPSHOT                          [3/5]
[INFO]   from vertx-grpc-server/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-server ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-server/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed dependency.
[INFO] Compiling 28 source files with javac [debug release 11 module-path] to target/classes
[INFO] Loaded data_object_converters code generator
[INFO] Generated model io.vertx.grpc.server.GrpcServerOptions: io.vertx.grpc.server.GrpcServerOptionsConverter
[WARNING] The following options were not recognized by any processor: '[maven.artifactId, docgen.source, docgen.output, maven.version, maven.groupId]'
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,53] module not found: io.vertx.grpc.transcoding
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,80] module not found: io.vertx.grpc.reflection
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,106] module not found: io.vertx.grpc.health
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,128] module not found: io.vertx.grpc.eventbus
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,53] module not found: io.vertx.grpc.transcoding
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,80] module not found: io.vertx.grpc.reflection
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,106] module not found: io.vertx.grpc.health
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,128] module not found: io.vertx.grpc.eventbus
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,53] module not found: io.vertx.grpc.transcoding
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,80] module not found: io.vertx.grpc.reflection
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,106] module not found: io.vertx.grpc.health
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,128] module not found: io.vertx.grpc.eventbus
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,53] module not found: io.vertx.grpc.transcoding
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,80] module not found: io.vertx.grpc.reflection
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,106] module not found: io.vertx.grpc.health
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/module-info.java:[17,128] module not found: io.vertx.grpc.eventbus
[INFO] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/io/vertx/grpc/server/ServiceMethodInvoker.java: Some input files use unchecked or unsafe operations.
[INFO] /workspace/vertx-grpc/vertx-grpc-server/src/main/java/io/vertx/grpc/server/ServiceMethodInvoker.java: Recompile with -Xlint:unchecked for details.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-server ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-server/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] All sources will be compiled, as no previous build data was detected
[INFO] Generating source code from 3 proto source files and 0 descriptor files (discovered a total of 3 proto source files and 0 descriptor files)
[INFO] Invoking protoc (enable debug logs for more details)
[INFO] protoc (pid 163) returned exit code 0 (success) after 18ms
[INFO] PROTOC SUCCEEDED: Protoc invocation succeeded.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-server ---
[INFO] Copying 1 resource from src/test/resources to target/test-classes
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed dependency.
[INFO] Compiling 59 source files with javac [debug release 11 module-path] to target/test-classes
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/test/java/io/vertx/tests/server/ServerRequestTest.java:[75,5] io.vertx.core.net.SelfSignedCertificate in io.vertx.core.net has been deprecated and marked for removal
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/test/java/io/vertx/tests/server/ServerRequestTest.java:[75,34] io.vertx.core.net.SelfSignedCertificate in io.vertx.core.net has been deprecated and marked for removal
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/test/java/io/vertx/tests/server/ServerRequestTest.java:[526,12] sendHead() in io.vertx.core.http.HttpClientRequest has been deprecated and marked for removal
[WARNING] /workspace/vertx-grpc/vertx-grpc-server/src/test/java/io/vertx/tests/server/ServerRequestTest.java:[554,12] sendHead() in io.vertx.core.http.HttpClientRequest has been deprecated and marked for removal
[INFO] /workspace/vertx-grpc/vertx-grpc-server/src/test/java/io/vertx/tests/server/ServiceRequestTest.java: /workspace/vertx-grpc/vertx-grpc-server/src/test/java/io/vertx/tests/server/ServiceRequestTest.java uses unchecked or unsafe operations.
[INFO] /workspace/vertx-grpc/vertx-grpc-server/src/test/java/io/vertx/tests/server/ServiceRequestTest.java: Recompile with -Xlint:unchecked for details.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-server ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-client >---------------------
[INFO] Building vertx-grpc-client 5.2.0-SNAPSHOT                          [4/5]
[INFO]   from vertx-grpc-client/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed dependency.
[INFO] Compiling 18 source files with javac [debug release 11 module-path] to target/classes
[INFO] Loaded data_object_converters code generator
[WARNING] The following options were not recognized by any processor: '[maven.artifactId, docgen.source, docgen.output, maven.version, maven.groupId]'
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/main/java/module-info.java:[14,54] module not found: io.vertx.tests.client
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/main/java/module-info.java:[14,76] module not found: io.vertx.grpc.eventbus
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/main/java/module-info.java:[14,54] module not found: io.vertx.tests.client
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/main/java/module-info.java:[14,76] module not found: io.vertx.grpc.eventbus
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/main/java/module-info.java:[14,54] module not found: io.vertx.tests.client
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/main/java/module-info.java:[14,76] module not found: io.vertx.grpc.eventbus
[INFO] /workspace/vertx-grpc/vertx-grpc-client/src/main/java/io/vertx/grpc/client/impl/GrpcClientBuilderImpl.java: /workspace/vertx-grpc/vertx-grpc-client/src/main/java/io/vertx/grpc/client/impl/GrpcClientBuilderImpl.java uses unchecked or unsafe operations.
[INFO] /workspace/vertx-grpc/vertx-grpc-client/src/main/java/io/vertx/grpc/client/impl/GrpcClientBuilderImpl.java: Recompile with -Xlint:unchecked for details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed dependency.
[INFO] Compiling 9 source files with javac [debug release 11 module-path] to target/test-classes
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/test/java/io/vertx/tests/client/ClientConfigurationTest.java:[42,5] io.vertx.core.net.SelfSignedCertificate in io.vertx.core.net has been deprecated and marked for removal
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/test/java/io/vertx/tests/client/ClientConfigurationTest.java:[42,34] io.vertx.core.net.SelfSignedCertificate in io.vertx.core.net has been deprecated and marked for removal
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/test/java/io/vertx/tests/client/ClientRequestTest.java:[92,5] io.vertx.core.net.SelfSignedCertificate in io.vertx.core.net has been deprecated and marked for removal
[WARNING] /workspace/vertx-grpc/vertx-grpc-client/src/test/java/io/vertx/tests/client/ClientRequestTest.java:[92,34] io.vertx.core.net.SelfSignedCertificate in io.vertx.core.net has been deprecated and marked for removal
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-client ---
[INFO] 
[INFO] --------------------< io.vertx:vertx-grpc-eventbus >--------------------
[INFO] Building vertx-grpc-eventbus 5.2.0-SNAPSHOT                        [5/5]
[INFO]   from vertx-grpc-eventbus/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- protobuf:3.10.3:generate (compile) @ vertx-grpc-eventbus ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-eventbus/src/main/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-eventbus/target/generated-sources/protobuf" as a Maven main source root for compiler plugins
[INFO] All sources will be compiled, as no previous build data was detected
[INFO] Generating source code from 1 proto source file and 0 descriptor files (discovered a total of 1 proto source file and 0 descriptor files)
[INFO] Invoking protoc (enable debug logs for more details)
[INFO] protoc (pid 176) returned exit code 0 (success) after 7ms
[INFO] PROTOC SUCCEEDED: Protoc invocation succeeded.
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed dependency.
[INFO] Compiling 34 source files with javac [debug release 11 module-path] to target/classes
[INFO] Loaded data_object_converters code generator
[WARNING] The following options were not recognized by any processor: '[maven.artifactId, docgen.source, docgen.output, maven.version, maven.groupId]'
[WARNING] /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/java/module-info.java:[14,56] module not found: io.vertx.tests.eventbus
[WARNING] /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/java/module-info.java:[14,56] module not found: io.vertx.tests.eventbus
[WARNING] /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/java/module-info.java:[14,56] module not found: io.vertx.tests.eventbus
[INFO] /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcServerImpl.java: /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcServerImpl.java uses unchecked or unsafe operations.
[INFO] /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcServerImpl.java: Recompile with -Xlint:unchecked for details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed dependency.
[INFO] Compiling 4 source files with javac [debug release 11 module-path] to target/test-classes
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-eventbus ---
[INFO] Using auto detected provider org.apache.maven.surefire.junit4.JUnit4Provider
[INFO] 
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcServerTest
[INFO] Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.320 s -- in io.vertx.tests.eventbus.EventBusGrpcServerTest
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcStreamingTest
[INFO] Tests run: 31, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 7.268 s -- in io.vertx.tests.eventbus.EventBusGrpcStreamingTest
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcClientTest
[INFO] Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.119 s -- in io.vertx.tests.eventbus.EventBusGrpcClientTest
[INFO] 
[INFO] Results:
[INFO] 
[INFO] Tests run: 46, Failures: 0, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Summary for vertx-grpc-aggregator 5.2.0-SNAPSHOT:
[INFO] 
[INFO] vertx-grpc-aggregator .............................. SUCCESS [  0.031 s]
[INFO] vertx-grpc-common .................................. SUCCESS [  1.680 s]
[INFO] vertx-grpc-server .................................. SUCCESS [  1.558 s]
[INFO] vertx-grpc-client .................................. SUCCESS [  0.513 s]
[INFO] vertx-grpc-eventbus ................................ SUCCESS [  9.495 s]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  13.413 s
[INFO] Finished at: 2026-11-26T10:22:42Z
[INFO] ------------------------------------------------------------------------
Nov 26, 2026 10:22:34 AM io.vertx.core.eventbus.impl.MessageConsumerImpl
WARNING: Discarding message since the consumer is not registered. address: grpc.eb.client.b32af9cf-0735-4a45-9095-e4f2a83efea3
Nov 26, 2026 10:22:34 AM io.vertx.core.eventbus.impl.MessageConsumerImpl
WARNING: Discarding message since the consumer is not registered. address: grpc.eb.server.9dcf8197-4f8b-4723-9cbf-29a94ffc3bee
Nov 26, 2026 10:22:36 AM io.vertx.core.eventbus.impl.MessageConsumerImpl
WARNING: Discarding message since the consumer is not registered. address: grpc.eb.server.23eafd74-4838-47e5-bebc-94c1bdb0ff47
Nov 26, 2026 10:22:41 AM io.vertx.core.eventbus.impl.MessageConsumerImpl
WARNING: Discarding message since the consumer is not registered. address: grpc.eb.client.6e42b1c1-d380-4353-9ed5-a53a1fa6f9e6
Nov 26, 2026 10:22:41 AM io.vertx.core.eventbus.impl.MessageConsumerImpl
WARNING: Discarding message since the consumer is not registered. address: grpc.eb.server.688ddaa5-5de6-4ded-9736-b5d60c3a416b
[outcome] ── PASS_TO_PASS (pristine tests) ──
[outcome] [apply] graded test patch applied via git-apply
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Build Order:
[INFO] 
[INFO] vertx-grpc-aggregator                                              [pom]
[INFO] vertx-grpc-common                                                  [jar]
[INFO] vertx-grpc-server                                                  [jar]
[INFO] vertx-grpc-client                                                  [jar]
[INFO] vertx-grpc-eventbus                                                [jar]
[INFO] 
[INFO] -------------------< io.vertx:vertx-grpc-aggregator >-------------------
[INFO] Building vertx-grpc-aggregator 5.2.0-SNAPSHOT                      [1/5]
[INFO]   from pom.xml
[INFO] --------------------------------[ pom ]---------------------------------
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-common >---------------------
[INFO] Building vertx-grpc-common 5.2.0-SNAPSHOT                          [2/5]
[INFO]   from vertx-grpc-common/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-common ---
[INFO] Copying 1 resource from src/main/resources to target/classes
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-common ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-common/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-common ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-common/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-common ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-server >---------------------
[INFO] Building vertx-grpc-server 5.2.0-SNAPSHOT                          [3/5]
[INFO]   from vertx-grpc-server/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-server ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-server/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-server ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-server/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 3 proto source files and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-server ---
[INFO] Copying 1 resource from src/test/resources to target/test-classes
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-server ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-client >---------------------
[INFO] Building vertx-grpc-client 5.2.0-SNAPSHOT                          [4/5]
[INFO]   from vertx-grpc-client/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-client ---
[INFO] 
[INFO] --------------------< io.vertx:vertx-grpc-eventbus >--------------------
[INFO] Building vertx-grpc-eventbus 5.2.0-SNAPSHOT                        [5/5]
[INFO]   from vertx-grpc-eventbus/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- protobuf:3.10.3:generate (compile) @ vertx-grpc-eventbus ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-eventbus/src/main/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-eventbus/target/generated-sources/protobuf" as a Maven main source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Recompiling the module because of changed source code.
[INFO] Compiling 6 source files with javac [debug release 11 module-path] to target/test-classes
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-eventbus ---
[INFO] Using auto detected provider org.apache.maven.surefire.junit4.JUnit4Provider
[INFO] 
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcStreamingTest
[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.198 s <<< FAILURE! -- in io.vertx.tests.eventbus.EventBusGrpcStreamingTest
[ERROR] io.vertx.tests.eventbus.EventBusGrpcStreamingTest.testQueuedWriteCompletesOnDrain -- Time elapsed: 0.171 s <<< FAILURE!
java.lang.AssertionError: Expected to have more than one message: 1
	at junit@4.13.1/org.junit.Assert.fail(Assert.java:89)
	at junit@4.13.1/org.junit.Assert.assertTrue(Assert.java:42)
	at io.vertx.tests.eventbus/io.vertx.tests.eventbus.EventBusGrpcStreamingTest.testQueuedWriteCompletesOnDrain(EventBusGrpcStreamingTest.java:315)
	at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)
	at java.base/java.lang.reflect.Method.invoke(Method.java:580)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner.invokeTestMethod(VertxUnitRunner.java:93)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner.lambda$invokeExplosively$0(VertxUnitRunner.java:114)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.impl.TestContextImpl.run(TestContextImpl.java:90)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner.invokeExplosively(VertxUnitRunner.java:130)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner$1.evaluate(VertxUnitRunner.java:84)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner$2.evaluate(VertxUnitRunner.java:196)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner$3.evaluate(VertxUnitRunner.java:211)
	at junit@4.13.1/org.junit.runners.ParentRunner$3.evaluate(ParentRunner.java:306)
	at junit@4.13.1/org.junit.runners.BlockJUnit4ClassRunner$1.evaluate(BlockJUnit4ClassRunner.java:100)
	at junit@4.13.1/org.junit.runners.ParentRunner.runLeaf(ParentRunner.java:366)
	at junit@4.13.1/org.junit.runners.BlockJUnit4ClassRunner.runChild(BlockJUnit4ClassRunner.java:103)
	at junit@4.13.1/org.junit.runners.BlockJUnit4ClassRunner.runChild(BlockJUnit4ClassRunner.java:63)
	at junit@4.13.1/org.junit.runners.ParentRunner$4.run(ParentRunner.java:331)
	at junit@4.13.1/org.junit.runners.ParentRunner$1.schedule(ParentRunner.java:79)
	at junit@4.13.1/org.junit.runners.ParentRunner.runChildren(ParentRunner.java:329)
	at junit@4.13.1/org.junit.runners.ParentRunner.access$100(ParentRunner.java:66)
	at junit@4.13.1/org.junit.runners.ParentRunner$2.evaluate(ParentRunner.java:293)
	at junit@4.13.1/org.junit.runners.ParentRunner$3.evaluate(ParentRunner.java:306)
	at junit@4.13.1/org.junit.runners.ParentRunner.run(ParentRunner.java:413)
	at org.apache.maven.surefire.junit4.JUnit4Provider.execute(JUnit4Provider.java:316)
	at org.apache.maven.surefire.junit4.JUnit4Provider.executeWithRerun(JUnit4Provider.java:240)
	at org.apache.maven.surefire.junit4.JUnit4Provider.executeTestSet(JUnit4Provider.java:214)
	at org.apache.maven.surefire.junit4.JUnit4Provider.invoke(JUnit4Provider.java:155)
	at org.apache.maven.surefire.booter.ForkedBooter.runSuitesInProcess(ForkedBooter.java:385)
	at org.apache.maven.surefire.booter.ForkedBooter.execute(ForkedBooter.java:162)
	at org.apache.maven.surefire.booter.ForkedBooter.run(ForkedBooter.java:507)
	at org.apache.maven.surefire.booter.ForkedBooter.main(ForkedBooter.java:495)

[INFO] Running io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.023 s -- in io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] 
[INFO] Results:
[INFO] 
[ERROR] Failures: 
[ERROR]   EventBusGrpcStreamingTest.testQueuedWriteCompletesOnDrain:315 Expected to have more than one message: 1
[INFO] 
[ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Summary for vertx-grpc-aggregator 5.2.0-SNAPSHOT:
[INFO] 
[INFO] vertx-grpc-aggregator .............................. SUCCESS [  0.028 s]
[INFO] vertx-grpc-common .................................. SUCCESS [  0.718 s]
[INFO] vertx-grpc-server .................................. SUCCESS [  0.419 s]
[INFO] vertx-grpc-client .................................. SUCCESS [  0.122 s]
[INFO] vertx-grpc-eventbus ................................ FAILURE [  1.144 s]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD FAILURE
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  2.550 s
[INFO] Finished at: 2026-11-26T10:22:45Z
[INFO] ------------------------------------------------------------------------
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:3.5.3:test (default-test) on project vertx-grpc-eventbus: There are test failures.
[ERROR] 
[ERROR] See /workspace/vertx-grpc/vertx-grpc-eventbus/target/surefire-reports for the individual test results.
[ERROR] See dump files (if any exist) [date].dump, [date]-jvmRun[N].dump and [date].dumpstream.
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
[ERROR] 
[ERROR] After correcting the problems, you can resume the build with the command
[ERROR]   mvn <args> -rf :vertx-grpc-eventbus
[outcome] [attribute] group is RED -- re-running 5 ids individually to attribute
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Build Order:
[INFO] 
[INFO] vertx-grpc-aggregator                                              [pom]
[INFO] vertx-grpc-common                                                  [jar]
[INFO] vertx-grpc-server                                                  [jar]
[INFO] vertx-grpc-client                                                  [jar]
[INFO] vertx-grpc-eventbus                                                [jar]
[INFO] 
[INFO] -------------------< io.vertx:vertx-grpc-aggregator >-------------------
[INFO] Building vertx-grpc-aggregator 5.2.0-SNAPSHOT                      [1/5]
[INFO]   from pom.xml
[INFO] --------------------------------[ pom ]---------------------------------
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-common >---------------------
[INFO] Building vertx-grpc-common 5.2.0-SNAPSHOT                          [2/5]
[INFO]   from vertx-grpc-common/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-common ---
[INFO] Copying 1 resource from src/main/resources to target/classes
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-common ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-common/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-common ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-common/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-common ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-server >---------------------
[INFO] Building vertx-grpc-server 5.2.0-SNAPSHOT                          [3/5]
[INFO]   from vertx-grpc-server/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-server ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-server/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-server ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-server/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 3 proto source files and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-server ---
[INFO] Copying 1 resource from src/test/resources to target/test-classes
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-server ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-client >---------------------
[INFO] Building vertx-grpc-client 5.2.0-SNAPSHOT                          [4/5]
[INFO]   from vertx-grpc-client/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-client ---
[INFO] 
[INFO] --------------------< io.vertx:vertx-grpc-eventbus >--------------------
[INFO] Building vertx-grpc-eventbus 5.2.0-SNAPSHOT                        [5/5]
[INFO]   from vertx-grpc-eventbus/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- protobuf:3.10.3:generate (compile) @ vertx-grpc-eventbus ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-eventbus/src/main/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-eventbus/target/generated-sources/protobuf" as a Maven main source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-eventbus ---
[INFO] Using auto detected provider org.apache.maven.surefire.junit4.JUnit4Provider
[INFO] 
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.188 s -- in io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] 
[INFO] Results:
[INFO] 
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Summary for vertx-grpc-aggregator 5.2.0-SNAPSHOT:
[INFO] 
[INFO] vertx-grpc-aggregator .............................. SUCCESS [  0.028 s]
[INFO] vertx-grpc-common .................................. SUCCESS [  0.743 s]
[INFO] vertx-grpc-server .................................. SUCCESS [  0.460 s]
[INFO] vertx-grpc-client .................................. SUCCESS [  0.125 s]
[INFO] vertx-grpc-eventbus ................................ SUCCESS [  0.469 s]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  1.944 s
[INFO] Finished at: 2026-11-26T10:22:48Z
[INFO] ------------------------------------------------------------------------
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Build Order:
[INFO] 
[INFO] vertx-grpc-aggregator                                              [pom]
[INFO] vertx-grpc-common                                                  [jar]
[INFO] vertx-grpc-server                                                  [jar]
[INFO] vertx-grpc-client                                                  [jar]
[INFO] vertx-grpc-eventbus                                                [jar]
[INFO] 
[INFO] -------------------< io.vertx:vertx-grpc-aggregator >-------------------
[INFO] Building vertx-grpc-aggregator 5.2.0-SNAPSHOT                      [1/5]
[INFO]   from pom.xml
[INFO] --------------------------------[ pom ]---------------------------------
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-common >---------------------
[INFO] Building vertx-grpc-common 5.2.0-SNAPSHOT                          [2/5]
[INFO]   from vertx-grpc-common/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-common ---
[INFO] Copying 1 resource from src/main/resources to target/classes
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-common ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-common/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-common ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-common/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-common ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-server >---------------------
[INFO] Building vertx-grpc-server 5.2.0-SNAPSHOT                          [3/5]
[INFO]   from vertx-grpc-server/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-server ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-server/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-server ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-server/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 3 proto source files and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-server ---
[INFO] Copying 1 resource from src/test/resources to target/test-classes
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-server ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-client >---------------------
[INFO] Building vertx-grpc-client 5.2.0-SNAPSHOT                          [4/5]
[INFO]   from vertx-grpc-client/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-client ---
[INFO] 
[INFO] --------------------< io.vertx:vertx-grpc-eventbus >--------------------
[INFO] Building vertx-grpc-eventbus 5.2.0-SNAPSHOT                        [5/5]
[INFO]   from vertx-grpc-eventbus/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- protobuf:3.10.3:generate (compile) @ vertx-grpc-eventbus ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-eventbus/src/main/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-eventbus/target/generated-sources/protobuf" as a Maven main source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-eventbus ---
[INFO] Using auto detected provider org.apache.maven.surefire.junit4.JUnit4Provider
[INFO] 
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.191 s -- in io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] 
[INFO] Results:
[INFO] 
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Summary for vertx-grpc-aggregator 5.2.0-SNAPSHOT:
[INFO] 
[INFO] vertx-grpc-aggregator .............................. SUCCESS [  0.027 s]
[INFO] vertx-grpc-common .................................. SUCCESS [  0.703 s]
[INFO] vertx-grpc-server .................................. SUCCESS [  0.434 s]
[INFO] vertx-grpc-client .................................. SUCCESS [  0.116 s]
[INFO] vertx-grpc-eventbus ................................ SUCCESS [  0.478 s]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  1.887 s
[INFO] Finished at: 2026-11-26T10:22:50Z
[INFO] ------------------------------------------------------------------------
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Build Order:
[INFO] 
[INFO] vertx-grpc-aggregator                                              [pom]
[INFO] vertx-grpc-common                                                  [jar]
[INFO] vertx-grpc-server                                                  [jar]
[INFO] vertx-grpc-client                                                  [jar]
[INFO] vertx-grpc-eventbus                                                [jar]
[INFO] 
[INFO] -------------------< io.vertx:vertx-grpc-aggregator >-------------------
[INFO] Building vertx-grpc-aggregator 5.2.0-SNAPSHOT                      [1/5]
[INFO]   from pom.xml
[INFO] --------------------------------[ pom ]---------------------------------
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-common >---------------------
[INFO] Building vertx-grpc-common 5.2.0-SNAPSHOT                          [2/5]
[INFO]   from vertx-grpc-common/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-common ---
[INFO] Copying 1 resource from src/main/resources to target/classes
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-common ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-common/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-common ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-common/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-common ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-server >---------------------
[INFO] Building vertx-grpc-server 5.2.0-SNAPSHOT                          [3/5]
[INFO]   from vertx-grpc-server/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-server ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-server/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-server ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-server/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 3 proto source files and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-server ---
[INFO] Copying 1 resource from src/test/resources to target/test-classes
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-server ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-client >---------------------
[INFO] Building vertx-grpc-client 5.2.0-SNAPSHOT                          [4/5]
[INFO]   from vertx-grpc-client/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-client ---
[INFO] 
[INFO] --------------------< io.vertx:vertx-grpc-eventbus >--------------------
[INFO] Building vertx-grpc-eventbus 5.2.0-SNAPSHOT                        [5/5]
[INFO]   from vertx-grpc-eventbus/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- protobuf:3.10.3:generate (compile) @ vertx-grpc-eventbus ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-eventbus/src/main/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-eventbus/target/generated-sources/protobuf" as a Maven main source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-eventbus ---
[INFO] Using auto detected provider org.apache.maven.surefire.junit4.JUnit4Provider
[INFO] 
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.189 s -- in io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] 
[INFO] Results:
[INFO] 
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Summary for vertx-grpc-aggregator 5.2.0-SNAPSHOT:
[INFO] 
[INFO] vertx-grpc-aggregator .............................. SUCCESS [  0.028 s]
[INFO] vertx-grpc-common .................................. SUCCESS [  0.731 s]
[INFO] vertx-grpc-server .................................. SUCCESS [  0.435 s]
[INFO] vertx-grpc-client .................................. SUCCESS [  0.126 s]
[INFO] vertx-grpc-eventbus ................................ SUCCESS [  0.478 s]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  1.913 s
[INFO] Finished at: 2026-11-26T10:22:53Z
[INFO] ------------------------------------------------------------------------
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Build Order:
[INFO] 
[INFO] vertx-grpc-aggregator                                              [pom]
[INFO] vertx-grpc-common                                                  [jar]
[INFO] vertx-grpc-server                                                  [jar]
[INFO] vertx-grpc-client                                                  [jar]
[INFO] vertx-grpc-eventbus                                                [jar]
[INFO] 
[INFO] -------------------< io.vertx:vertx-grpc-aggregator >-------------------
[INFO] Building vertx-grpc-aggregator 5.2.0-SNAPSHOT                      [1/5]
[INFO]   from pom.xml
[INFO] --------------------------------[ pom ]---------------------------------
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-common >---------------------
[INFO] Building vertx-grpc-common 5.2.0-SNAPSHOT                          [2/5]
[INFO]   from vertx-grpc-common/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-common ---
[INFO] Copying 1 resource from src/main/resources to target/classes
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-common ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-common/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-common ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-common/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-common ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-server >---------------------
[INFO] Building vertx-grpc-server 5.2.0-SNAPSHOT                          [3/5]
[INFO]   from vertx-grpc-server/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-server ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-server/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-server ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-server/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 3 proto source files and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-server ---
[INFO] Copying 1 resource from src/test/resources to target/test-classes
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-server ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-client >---------------------
[INFO] Building vertx-grpc-client 5.2.0-SNAPSHOT                          [4/5]
[INFO]   from vertx-grpc-client/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-client ---
[INFO] 
[INFO] --------------------< io.vertx:vertx-grpc-eventbus >--------------------
[INFO] Building vertx-grpc-eventbus 5.2.0-SNAPSHOT                        [5/5]
[INFO]   from vertx-grpc-eventbus/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- protobuf:3.10.3:generate (compile) @ vertx-grpc-eventbus ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-eventbus/src/main/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-eventbus/target/generated-sources/protobuf" as a Maven main source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-eventbus ---
[INFO] Using auto detected provider org.apache.maven.surefire.junit4.JUnit4Provider
[INFO] 
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.194 s -- in io.vertx.tests.eventbus.EventBusGrpcContestTest
[INFO] 
[INFO] Results:
[INFO] 
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Summary for vertx-grpc-aggregator 5.2.0-SNAPSHOT:
[INFO] 
[INFO] vertx-grpc-aggregator .............................. SUCCESS [  0.027 s]
[INFO] vertx-grpc-common .................................. SUCCESS [  0.732 s]
[INFO] vertx-grpc-server .................................. SUCCESS [  0.432 s]
[INFO] vertx-grpc-client .................................. SUCCESS [  0.122 s]
[INFO] vertx-grpc-eventbus ................................ SUCCESS [  0.472 s]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  1.903 s
[INFO] Finished at: 2026-11-26T10:22:56Z
[INFO] ------------------------------------------------------------------------
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Build Order:
[INFO] 
[INFO] vertx-grpc-aggregator                                              [pom]
[INFO] vertx-grpc-common                                                  [jar]
[INFO] vertx-grpc-server                                                  [jar]
[INFO] vertx-grpc-client                                                  [jar]
[INFO] vertx-grpc-eventbus                                                [jar]
[INFO] 
[INFO] -------------------< io.vertx:vertx-grpc-aggregator >-------------------
[INFO] Building vertx-grpc-aggregator 5.2.0-SNAPSHOT                      [1/5]
[INFO]   from pom.xml
[INFO] --------------------------------[ pom ]---------------------------------
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-common >---------------------
[INFO] Building vertx-grpc-common 5.2.0-SNAPSHOT                          [2/5]
[INFO]   from vertx-grpc-common/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-common ---
[INFO] Copying 1 resource from src/main/resources to target/classes
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-common ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-common/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-common/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-common ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-common/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-common ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-common ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-server >---------------------
[INFO] Building vertx-grpc-server 5.2.0-SNAPSHOT                          [3/5]
[INFO]   from vertx-grpc-server/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-server ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-server/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- protobuf:3.10.3:generate-test (test-compile) @ vertx-grpc-server ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-server/src/test/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Attempting to resolve artifact "io.grpc:protoc-gen-grpc-java:exe:linux-aarch_64:1.70.0"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-server/target/generated-test-sources/protobuf" as a Maven test source root for compiler plugins
[INFO] Found 3 proto source files and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-server ---
[INFO] Copying 1 resource from src/test/resources to target/test-classes
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-server ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-server ---
[INFO] 
[INFO] ---------------------< io.vertx:vertx-grpc-client >---------------------
[INFO] Building vertx-grpc-client 5.2.0-SNAPSHOT                          [4/5]
[INFO]   from vertx-grpc-client/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-client ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-client/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-client ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-client ---
[INFO] 
[INFO] --------------------< io.vertx:vertx-grpc-eventbus >--------------------
[INFO] Building vertx-grpc-eventbus 5.2.0-SNAPSHOT                        [5/5]
[INFO]   from vertx-grpc-eventbus/pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- protobuf:3.10.3:generate (compile) @ vertx-grpc-eventbus ---
[INFO] Ignoring non-existent path "/workspace/vertx-grpc/vertx-grpc-eventbus/src/main/protobuf"
[INFO] Attempting to resolve artifact "com.google.protobuf:protoc:exe:linux-aarch_64:4.29.3"
[INFO] Registering "/workspace/vertx-grpc/vertx-grpc-eventbus/target/generated-sources/protobuf" as a Maven main source root for compiler plugins
[INFO] Found 1 proto source file and 0 descriptor files to compile, but all are up-to-date so none will be built this time
[INFO] NOTHING TO DO: There is nothing to do. If this is unexpected, review the above logs for more details.
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/main/resources
[INFO] 
[INFO] --- compiler:3.14.0:compile (default-compile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- resources:3.3.1:testResources (default-testResources) @ vertx-grpc-eventbus ---
[INFO] skip non existing resourceDirectory /workspace/vertx-grpc/vertx-grpc-eventbus/src/test/resources
[INFO] 
[INFO] --- compiler:3.14.0:testCompile (default-testCompile) @ vertx-grpc-eventbus ---
[WARNING]  Parameter 'optimize' (user property 'maven.compiler.optimize') is deprecated: This property is a no-op in javac.
[INFO] Nothing to compile - all classes are up to date.
[INFO] 
[INFO] --- surefire:3.5.3:test (default-test) @ vertx-grpc-eventbus ---
[INFO] Using auto detected provider org.apache.maven.surefire.junit4.JUnit4Provider
[INFO] 
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running io.vertx.tests.eventbus.EventBusGrpcStreamingTest
[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.201 s <<< FAILURE! -- in io.vertx.tests.eventbus.EventBusGrpcStreamingTest
[ERROR] io.vertx.tests.eventbus.EventBusGrpcStreamingTest.testQueuedWriteCompletesOnDrain -- Time elapsed: 0.175 s <<< FAILURE!
java.lang.AssertionError: Expected to have more than one message: 1
	at junit@4.13.1/org.junit.Assert.fail(Assert.java:89)
	at junit@4.13.1/org.junit.Assert.assertTrue(Assert.java:42)
	at io.vertx.tests.eventbus/io.vertx.tests.eventbus.EventBusGrpcStreamingTest.testQueuedWriteCompletesOnDrain(EventBusGrpcStreamingTest.java:315)
	at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)
	at java.base/java.lang.reflect.Method.invoke(Method.java:580)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner.invokeTestMethod(VertxUnitRunner.java:93)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner.lambda$invokeExplosively$0(VertxUnitRunner.java:114)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.impl.TestContextImpl.run(TestContextImpl.java:90)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner.invokeExplosively(VertxUnitRunner.java:130)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner$1.evaluate(VertxUnitRunner.java:84)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner$2.evaluate(VertxUnitRunner.java:196)
	at io.vertx.testing.unit@5.2.0-SNAPSHOT/io.vertx.ext.unit.junit.VertxUnitRunner$3.evaluate(VertxUnitRunner.java:211)
	at junit@4.13.1/org.junit.runners.ParentRunner$3.evaluate(ParentRunner.java:306)
	at junit@4.13.1/org.junit.runners.BlockJUnit4ClassRunner$1.evaluate(BlockJUnit4ClassRunner.java:100)
	at junit@4.13.1/org.junit.runners.ParentRunner.runLeaf(ParentRunner.java:366)
	at junit@4.13.1/org.junit.runners.BlockJUnit4ClassRunner.runChild(BlockJUnit4ClassRunner.java:103)
	at junit@4.13.1/org.junit.runners.BlockJUnit4ClassRunner.runChild(BlockJUnit4ClassRunner.java:63)
	at junit@4.13.1/org.junit.runners.ParentRunner$4.run(ParentRunner.java:331)
	at junit@4.13.1/org.junit.runners.ParentRunner$1.schedule(ParentRunner.java:79)
	at junit@4.13.1/org.junit.runners.ParentRunner.runChildren(ParentRunner.java:329)
	at junit@4.13.1/org.junit.runners.ParentRunner.access$100(ParentRunner.java:66)
	at junit@4.13.1/org.junit.runners.ParentRunner$2.evaluate(ParentRunner.java:293)
	at junit@4.13.1/org.junit.runners.ParentRunner$3.evaluate(ParentRunner.java:306)
	at junit@4.13.1/org.junit.runners.ParentRunner.run(ParentRunner.java:413)
	at org.apache.maven.surefire.junit4.JUnit4Provider.execute(JUnit4Provider.java:316)
	at org.apache.maven.surefire.junit4.JUnit4Provider.executeWithRerun(JUnit4Provider.java:240)
	at org.apache.maven.surefire.junit4.JUnit4Provider.executeTestSet(JUnit4Provider.java:214)
	at org.apache.maven.surefire.junit4.JUnit4Provider.invoke(JUnit4Provider.java:155)
	at org.apache.maven.surefire.booter.ForkedBooter.runSuitesInProcess(ForkedBooter.java:385)
	at org.apache.maven.surefire.booter.ForkedBooter.execute(ForkedBooter.java:162)
	at org.apache.maven.surefire.booter.ForkedBooter.run(ForkedBooter.java:507)
	at org.apache.maven.surefire.booter.ForkedBooter.main(ForkedBooter.java:495)

[INFO] 
[INFO] Results:
[INFO] 
[ERROR] Failures: 
[ERROR]   EventBusGrpcStreamingTest.testQueuedWriteCompletesOnDrain:315 Expected to have more than one message: 1
[INFO] 
[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] Reactor Summary for vertx-grpc-aggregator 5.2.0-SNAPSHOT:
[INFO] 
[INFO] vertx-grpc-aggregator .............................. SUCCESS [  0.027 s]
[INFO] vertx-grpc-common .................................. SUCCESS [  0.705 s]
[INFO] vertx-grpc-server .................................. SUCCESS [  0.417 s]
[INFO] vertx-grpc-client .................................. SUCCESS [  0.116 s]
[INFO] vertx-grpc-eventbus ................................ FAILURE [  0.478 s]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD FAILURE
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  1.860 s
[INFO] Finished at: 2026-11-26T10:22:59Z
[INFO] ------------------------------------------------------------------------
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:3.5.3:test (default-test) on project vertx-grpc-eventbus: There are test failures.
[ERROR] 
[ERROR] See /workspace/vertx-grpc/vertx-grpc-eventbus/target/surefire-reports for the individual test results.
[ERROR] See dump files (if any exist) [date].dump, [date]-jvmRun[N].dump and [date].dumpstream.
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
[ERROR] 
[ERROR] After correcting the problems, you can resume the build with the command
[ERROR]   mvn <args> -rf :vertx-grpc-eventbus
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=1 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.8 resolved=False tamper=0
[process] [side] build check skipped (TASK_LANG=java)
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=1.0000
[process] [process.json] judge=42.0 test_output=1.0
[compose] reward=0.8 final_score=0.809322 outcome=0.8 process=0.855932 alpha=0.083333 gate=1 n_targets=5 quality_gate=undelivered

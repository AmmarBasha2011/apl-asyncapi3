"""مولّد تلقائياً — مكتبة asyncapi3 لـ APL.

مكتبة asyncapi3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asyncapi3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNCAPI3_FUNCS = {
    "اسينكابي_3_موديلس_أساس_تاج": "asyncapi3.models.base.Tag",
    "اسينكابي_3_موديلس_أساس_ريفيرينك": "asyncapi3.models.base.Reference",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل": "asyncapi3.models.base_models.PatternedRootModel",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_باراميتير_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[Parameter, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_تاج_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[Tag, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_تشانيل_بيندينجس_وبجيكت_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[ChannelBindingsObject, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_تشانيل_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[Channel, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_سيرفير_بيندينجس_وبجيكت_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[ServerBindingsObject, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_سيرفير_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[Server, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_سيرفير_فاريابل_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[ServerVariable, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_سيكوريتي_ستشيم_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[SecurityScheme, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_كوريلاتيون_ID_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[CorrelationID, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_مولتي_فورمات_ستشيما_ستشيما_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[MultiFormatSchema, Schema, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_ميساج_بيندينجس_وبجيكت_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[MessageBindingsObject, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_ميساج_تريت_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[MessageTrait, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_ميساج_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[Message, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_وبيراتيون_بيندينجس_وبجيكت_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[OperationBindingsObject, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_وبيراتيون_تريت_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[OperationTrait, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_وبيراتيون_ريبلي_ادريس_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[OperationReplyAddress, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_وبيراتيون_ريبلي_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[OperationReply, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_وبيراتيون_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[Operation, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_اتحاد_يكستيرنال_دوكومينتاتيون_ريفيرينك": "asyncapi3.models.base_models.PatternedRootModel[Union[ExternalDocumentation, Reference]]",
    "اسينكابي_3_موديلس_أساس_موديلس_باتيرنيد_روت_موديل_فاليدات_باتيرنيد_مفاتيح": "asyncapi3.models.base_models.PatternedRootModel.validate_patterned_keys",
    "اسينكابي_3_موديلس_أساس_موديلس_نون_يكستيندابل_أساس_موديل": "asyncapi3.models.base_models.NonExtendableBaseModel",
    "اسينكابي_3_موديلس_أساس_موديلس_يكستيندابل_أساس_موديل": "asyncapi3.models.base_models.ExtendableBaseModel",
    "اسينكابي_3_موديلس_أساس_موديلس_يكستيندابل_أساس_موديل_فاليدات_يكستينسيونس": "asyncapi3.models.base_models.ExtendableBaseModel.validate_extensions",
    "اسينكابي_3_موديلس_أساس_يكستيرنال_دوكومينتاتيون": "asyncapi3.models.base.ExternalDocumentation",
    "اسينكابي_3_موديلس_اسينكابي_اسينك_API_3": "asyncapi3.models.asyncapi.AsyncAPI3",
    "اسينكابي_3_موديلس_اسينكابي_اسينك_API_3_فاليدات_اسينكابي_فيرسيون": "asyncapi3.models.asyncapi.AsyncAPI3.validate_asyncapi_version",
    "اسينكابي_3_موديلس_بيندينجس_امقب_1_AMQP_1_تشانيل_بيندينجس": "asyncapi3.models.bindings.amqp1.AMQP1ChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_امقب_1_AMQP_1_سيرفير_بيندينجس": "asyncapi3.models.bindings.amqp1.AMQP1ServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_امقب_1_AMQP_1_ميساج_بيندينجس": "asyncapi3.models.bindings.amqp1.AMQP1MessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_امقب_1_AMQP_1_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.amqp1.AMQP1OperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_امقب_AMQP_تشانيل_بيندينجس": "asyncapi3.models.bindings.amqp.AMQPChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_امقب_AMQP_تشانيل_بيندينجس_فاليدات_يكستشانج_كويوي_ديبيندينج_عند_هل": "asyncapi3.models.bindings.amqp.AMQPChannelBindings.validate_exchange_queue_depending_on_is",
    "اسينكابي_3_موديلس_بيندينجس_امقب_AMQP_سيرفير_بيندينجس": "asyncapi3.models.bindings.amqp.AMQPServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_امقب_AMQP_كويوي": "asyncapi3.models.bindings.amqp.AMQPQueue",
    "اسينكابي_3_موديلس_بيندينجس_امقب_AMQP_ميساج_بيندينجس": "asyncapi3.models.bindings.amqp.AMQPMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_امقب_AMQP_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.amqp.AMQPOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_امقب_AMQP_وبيراتيون_بيندينجس_فاليدات_يكسبيراتيون": "asyncapi3.models.bindings.amqp.AMQPOperationBindings.validate_expiration",
    "اسينكابي_3_موديلس_بيندينجس_امقب_AMQP_يكستشانج": "asyncapi3.models.bindings.amqp.AMQPExchange",
    "اسينكابي_3_موديلس_بيندينجس_انيبوينتمق_انيبوينت_MQ_تشانيل_بيندينجس": "asyncapi3.models.bindings.anypointmq.AnypointMQChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_انيبوينتمق_انيبوينت_MQ_سيرفير_بيندينجس": "asyncapi3.models.bindings.anypointmq.AnypointMQServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_انيبوينتمق_انيبوينت_MQ_ميساج_بيندينجس": "asyncapi3.models.bindings.anypointmq.AnypointMQMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_انيبوينتمق_انيبوينت_MQ_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.anypointmq.AnypointMQOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_بولسار_بولسار_تشانيل_بيندينجس": "asyncapi3.models.bindings.pulsar.PulsarChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_بولسار_بولسار_ريتينتيون": "asyncapi3.models.bindings.pulsar.PulsarRetention",
    "اسينكابي_3_موديلس_بيندينجس_بولسار_بولسار_سيرفير_بيندينجس": "asyncapi3.models.bindings.pulsar.PulsarServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_بولسار_بولسار_ميساج_بيندينجس": "asyncapi3.models.bindings.pulsar.PulsarMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_بولسار_بولسار_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.pulsar.PulsarOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_جمس_JMS_تشانيل_بيندينجس": "asyncapi3.models.bindings.jms.JMSChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_جمس_JMS_سيرفير_بيندينجس": "asyncapi3.models.bindings.jms.JMSServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_جمس_JMS_ميساج_بيندينجس": "asyncapi3.models.bindings.jms.JMSMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_جمس_JMS_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.jms.JMSOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_جوجليبوبسوب_جوجل_بوب_سوب_تشانيل_بيندينجس": "asyncapi3.models.bindings.googlepubsub.GooglePubSubChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_جوجليبوبسوب_جوجل_بوب_سوب_ستشيما_ديفينيتيون": "asyncapi3.models.bindings.googlepubsub.GooglePubSubSchemaDefinition",
    "اسينكابي_3_موديلس_بيندينجس_جوجليبوبسوب_جوجل_بوب_سوب_ستشيما_سيتينجس": "asyncapi3.models.bindings.googlepubsub.GooglePubSubSchemaSettings",
    "اسينكابي_3_موديلس_بيندينجس_جوجليبوبسوب_جوجل_بوب_سوب_سيرفير_بيندينجس": "asyncapi3.models.bindings.googlepubsub.GooglePubSubServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_جوجليبوبسوب_جوجل_بوب_سوب_ميساج_بيندينجس": "asyncapi3.models.bindings.googlepubsub.GooglePubSubMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_جوجليبوبسوب_جوجل_بوب_سوب_ميساج_ستوراج_بوليسي": "asyncapi3.models.bindings.googlepubsub.GooglePubSubMessageStoragePolicy",
    "اسينكابي_3_موديلس_بيندينجس_جوجليبوبسوب_جوجل_بوب_سوب_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.googlepubsub.GooglePubSubOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_ريديس_ريديس_تشانيل_بيندينجس": "asyncapi3.models.bindings.redis.RedisChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_ريديس_ريديس_سيرفير_بيندينجس": "asyncapi3.models.bindings.redis.RedisServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_ريديس_ريديس_ميساج_بيندينجس": "asyncapi3.models.bindings.redis.RedisMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_ريديس_ريديس_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.redis.RedisOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_ستومب_STOMP_تشانيل_بيندينجس": "asyncapi3.models.bindings.stomp.STOMPChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_ستومب_STOMP_سيرفير_بيندينجس": "asyncapi3.models.bindings.stomp.STOMPServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_ستومب_STOMP_ميساج_بيندينجس": "asyncapi3.models.bindings.stomp.STOMPMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_ستومب_STOMP_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.stomp.STOMPOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_بوليسي": "asyncapi3.models.bindings.sqs.SQSPolicy",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_تشانيل_بيندينجس": "asyncapi3.models.bindings.sqs.SQSChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_ريدريف_بوليسي": "asyncapi3.models.bindings.sqs.SQSRedrivePolicy",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_ستاتيمينت": "asyncapi3.models.bindings.sqs.SQSStatement",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_سيرفير_بيندينجس": "asyncapi3.models.bindings.sqs.SQSServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_كويوي": "asyncapi3.models.bindings.sqs.SQSQueue",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_ميساج_بيندينجس": "asyncapi3.models.bindings.sqs.SQSMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.sqs.SQSOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_سقس_SQS_يدينتيفير": "asyncapi3.models.bindings.sqs.SQSIdentifier",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_بوليسي": "asyncapi3.models.bindings.sns.SNSPolicy",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_تشانيل_بيندينجس": "asyncapi3.models.bindings.sns.SNSChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_ديليفيري_بوليسي": "asyncapi3.models.bindings.sns.SNSDeliveryPolicy",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_ريدريف_بوليسي": "asyncapi3.models.bindings.sns.SNSRedrivePolicy",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_ستاتيمينت": "asyncapi3.models.bindings.sns.SNSStatement",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_سيرفير_بيندينجس": "asyncapi3.models.bindings.sns.SNSServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_كونسومير": "asyncapi3.models.bindings.sns.SNSConsumer",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_ميساج_بيندينجس": "asyncapi3.models.bindings.sns.SNSMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.sns.SNSOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_ورديرينج": "asyncapi3.models.bindings.sns.SNSOrdering",
    "اسينكابي_3_موديلس_بيندينجس_سنس_SNS_يدينتيفير": "asyncapi3.models.bindings.sns.SNSIdentifier",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_تشانيل_بيندينجس": "asyncapi3.models.bindings.solace.SolaceChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_توبيك": "asyncapi3.models.bindings.solace.SolaceTopic",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_ديستيناتيون": "asyncapi3.models.bindings.solace.SolaceDestination",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_ديستيناتيون_فاليدات_ديستيناتيون_فيلدس": "asyncapi3.models.bindings.solace.SolaceDestination.validate_destination_fields",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_سيرفير_بيندينجس": "asyncapi3.models.bindings.solace.SolaceServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_كويوي": "asyncapi3.models.bindings.solace.SolaceQueue",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_ميساج_بيندينجس": "asyncapi3.models.bindings.solace.SolaceMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.solace.SolaceOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_سولاك_سولاك_وبيراتيون_بيندينجس_فاليدات_بريوريتي": "asyncapi3.models.bindings.solace.SolaceOperationBindings.validate_priority",
    "اسينكابي_3_موديلس_بيندينجس_كافكا_كافكا_تشانيل_بيندينجس": "asyncapi3.models.bindings.kafka.KafkaChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_كافكا_كافكا_تشانيل_بيندينجس_فاليدات_بارتيتيونس": "asyncapi3.models.bindings.kafka.KafkaChannelBindings.validate_partitions",
    "اسينكابي_3_موديلس_بيندينجس_كافكا_كافكا_تشانيل_بيندينجس_فاليدات_ريبليكاس": "asyncapi3.models.bindings.kafka.KafkaChannelBindings.validate_replicas",
    "اسينكابي_3_موديلس_بيندينجس_كافكا_كافكا_توبيك_كونفيجوراتيون": "asyncapi3.models.bindings.kafka.KafkaTopicConfiguration",
    "اسينكابي_3_موديلس_بيندينجس_كافكا_كافكا_سيرفير_بيندينجس": "asyncapi3.models.bindings.kafka.KafkaServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_كافكا_كافكا_سيرفير_بيندينجس_فاليدات_ستشيما_ريجيستري_فيندور_ديبيندينسي": "asyncapi3.models.bindings.kafka.KafkaServerBindings.validate_schema_registry_vendor_dependency",
    "اسينكابي_3_موديلس_بيندينجس_كافكا_كافكا_ميساج_بيندينجس": "asyncapi3.models.bindings.kafka.KafkaMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_كافكا_كافكا_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.kafka.KafkaOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_كور_تشانيل_بيندينجس_وبجيكت": "asyncapi3.models.bindings.core.ChannelBindingsObject",
    "اسينكابي_3_موديلس_بيندينجس_كور_سيرفير_بيندينجس_وبجيكت": "asyncapi3.models.bindings.core.ServerBindingsObject",
    "اسينكابي_3_موديلس_بيندينجس_كور_ميساج_بيندينجس_وبجيكت": "asyncapi3.models.bindings.core.MessageBindingsObject",
    "اسينكابي_3_موديلس_بيندينجس_كور_وبيراتيون_بيندينجس_وبجيكت": "asyncapi3.models.bindings.core.OperationBindingsObject",
    "اسينكابي_3_موديلس_بيندينجس_مقت_5_MQTT_5_تشانيل_بيندينجس": "asyncapi3.models.bindings.mqtt5.MQTT5ChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_مقت_5_MQTT_5_سيرفير_بيندينجس": "asyncapi3.models.bindings.mqtt5.MQTT5ServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_مقت_5_MQTT_5_ميساج_بيندينجس": "asyncapi3.models.bindings.mqtt5.MQTT5MessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_مقت_5_MQTT_5_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.mqtt5.MQTT5OperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_مقت_MQTT_آخر_ويل": "asyncapi3.models.bindings.mqtt.MQTTLastWill",
    "اسينكابي_3_موديلس_بيندينجس_مقت_MQTT_تشانيل_بيندينجس": "asyncapi3.models.bindings.mqtt.MQTTChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_مقت_MQTT_سيرفير_بيندينجس": "asyncapi3.models.bindings.mqtt.MQTTServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_مقت_MQTT_ميساج_بيندينجس": "asyncapi3.models.bindings.mqtt.MQTTMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_مقت_MQTT_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.mqtt.MQTTOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_ميركور_ميركور_تشانيل_بيندينجس": "asyncapi3.models.bindings.mercure.MercureChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_ميركور_ميركور_سيرفير_بيندينجس": "asyncapi3.models.bindings.mercure.MercureServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_ميركور_ميركور_ميساج_بيندينجس": "asyncapi3.models.bindings.mercure.MercureMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_ميركور_ميركور_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.mercure.MercureOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_ناتس_NATS_تشانيل_بيندينجس": "asyncapi3.models.bindings.nats.NATSChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_ناتس_NATS_سيرفير_بيندينجس": "asyncapi3.models.bindings.nats.NATSServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_ناتس_NATS_ميساج_بيندينجس": "asyncapi3.models.bindings.nats.NATSMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_ناتس_NATS_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.nats.NATSOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_هتب_HTTP_تشانيل_بيندينجس": "asyncapi3.models.bindings.http.HTTPChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_هتب_HTTP_سيرفير_بيندينجس": "asyncapi3.models.bindings.http.HTTPServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_هتب_HTTP_ميساج_بيندينجس": "asyncapi3.models.bindings.http.HTTPMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_هتب_HTTP_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.http.HTTPOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_ويبسوكيتس_ويب_سوكيتس_تشانيل_بيندينجس": "asyncapi3.models.bindings.websockets.WebSocketsChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_ويبسوكيتس_ويب_سوكيتس_سيرفير_بيندينجس": "asyncapi3.models.bindings.websockets.WebSocketsServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_ويبسوكيتس_ويب_سوكيتس_ميساج_بيندينجس": "asyncapi3.models.bindings.websockets.WebSocketsMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_ويبسوكيتس_ويب_سوكيتس_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.websockets.WebSocketsOperationBindings",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_تشانيل_بيندينجس": "asyncapi3.models.bindings.ibmmq.IBMMQChannelBindings",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_تشانيل_بيندينجس_فاليدات_أقصى_مسج_طول": "asyncapi3.models.bindings.ibmmq.IBMMQChannelBindings.validate_max_msg_length",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_تشانيل_بيندينجس_فاليدات_كويوي_توبيك_كونسترينتس": "asyncapi3.models.bindings.ibmmq.IBMMQChannelBindings.validate_queue_topic_constraints",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_توبيك": "asyncapi3.models.bindings.ibmmq.IBMMQTopic",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_سيرفير_بيندينجس": "asyncapi3.models.bindings.ibmmq.IBMMQServerBindings",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_سيرفير_بيندينجس_فاليدات_هيرت_بيت_ينتيرفال": "asyncapi3.models.bindings.ibmmq.IBMMQServerBindings.validate_heart_beat_interval",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_كويوي": "asyncapi3.models.bindings.ibmmq.IBMMQQueue",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_ميساج_بيندينجس": "asyncapi3.models.bindings.ibmmq.IBMMQMessageBindings",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_ميساج_بيندينجس_فاليدات_هيديرس_كونسترينتس": "asyncapi3.models.bindings.ibmmq.IBMMQMessageBindings.validate_headers_constraints",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_ميساج_بيندينجس_فاليدات_يكسبيري": "asyncapi3.models.bindings.ibmmq.IBMMQMessageBindings.validate_expiry",
    "اسينكابي_3_موديلس_بيندينجس_يبمق_IBMMQ_وبيراتيون_بيندينجس": "asyncapi3.models.bindings.ibmmq.IBMMQOperationBindings",
    "اسينكابي_3_موديلس_تشانيل_باراميتير": "asyncapi3.models.channel.Parameter",
    "اسينكابي_3_موديلس_تشانيل_باراميتيرس": "asyncapi3.models.channel.Parameters",
    "اسينكابي_3_موديلس_تشانيل_تشانيل": "asyncapi3.models.channel.Channel",
    "اسينكابي_3_موديلس_تشانيل_تشانيل_فاليدات_باراميتيرس": "asyncapi3.models.channel.Channel.validate_parameters",
    "اسينكابي_3_موديلس_تشانيل_تشانيلس": "asyncapi3.models.channel.Channels",
    "اسينكابي_3_موديلس_ستشيما_ستشيما": "asyncapi3.models.schema.Schema",
    "اسينكابي_3_موديلس_ستشيما_مولتي_فورمات_ستشيما": "asyncapi3.models.schema.MultiFormatSchema",
    "اسينكابي_3_موديلس_سيرفير_سيرفير": "asyncapi3.models.server.Server",
    "اسينكابي_3_موديلس_سيرفير_سيرفير_فاريابل": "asyncapi3.models.server.ServerVariable",
    "اسينكابي_3_موديلس_سيرفير_سيرفيرس": "asyncapi3.models.server.Servers",
    "اسينكابي_3_موديلس_سيكوريتي_O_اوث_فلو": "asyncapi3.models.security.OAuthFlow",
    "اسينكابي_3_موديلس_سيكوريتي_O_اوث_فلوس": "asyncapi3.models.security.OAuthFlows",
    "اسينكابي_3_موديلس_سيكوريتي_O_اوث_فلوس_فاليدات_وث_فلوس_ريكويريمينتس": "asyncapi3.models.security.OAuthFlows.validate_oauth_flows_requirements",
    "اسينكابي_3_موديلس_سيكوريتي_سيكوريتي_ستشيم": "asyncapi3.models.security.SecurityScheme",
    "اسينكابي_3_موديلس_سيكوريتي_سيكوريتي_ستشيم_فاليدات_سيكوريتي_ستشيم_ديبيندينسيس": "asyncapi3.models.security.SecurityScheme.validate_security_scheme_dependencies",
    "اسينكابي_3_موديلس_سيكوريتي_كوريلاتيون_ID": "asyncapi3.models.security.CorrelationID",
    "اسينكابي_3_موديلس_سيكوريتي_كوريلاتيون_ID_فاليدات_رونتيم_يكسبريسيون": "asyncapi3.models.security.CorrelationID.validate_runtime_expression",
    "اسينكابي_3_موديلس_كومبونينتس_تاجس": "asyncapi3.models.components.Tags",
    "اسينكابي_3_موديلس_كومبونينتس_تشانيل_بيندينجس": "asyncapi3.models.components.ChannelBindings",
    "اسينكابي_3_موديلس_كومبونينتس_ريبلي_ادريسيس": "asyncapi3.models.components.ReplyAddresses",
    "اسينكابي_3_موديلس_كومبونينتس_ريبليس": "asyncapi3.models.components.Replies",
    "اسينكابي_3_موديلس_كومبونينتس_ستشيماس": "asyncapi3.models.components.Schemas",
    "اسينكابي_3_موديلس_كومبونينتس_سيرفير_بيندينجس": "asyncapi3.models.components.ServerBindings",
    "اسينكابي_3_موديلس_كومبونينتس_سيرفير_فاريابليس": "asyncapi3.models.components.ServerVariables",
    "اسينكابي_3_موديلس_كومبونينتس_سيكوريتي_ستشيميس": "asyncapi3.models.components.SecuritySchemes",
    "اسينكابي_3_موديلس_كومبونينتس_كوريلاتيون_I_دس": "asyncapi3.models.components.CorrelationIDs",
    "اسينكابي_3_موديلس_كومبونينتس_كومبونينتس": "asyncapi3.models.components.Components",
    "اسينكابي_3_موديلس_كومبونينتس_ميساج_بيندينجس": "asyncapi3.models.components.MessageBindings",
    "اسينكابي_3_موديلس_كومبونينتس_ميساج_تريتس": "asyncapi3.models.components.MessageTraits",
    "اسينكابي_3_موديلس_كومبونينتس_وبيراتيون_بيندينجس": "asyncapi3.models.components.OperationBindings",
    "اسينكابي_3_موديلس_كومبونينتس_وبيراتيون_تريتس": "asyncapi3.models.components.OperationTraits",
    "اسينكابي_3_موديلس_كومبونينتس_يكستيرنال_دوكس": "asyncapi3.models.components.ExternalDocs",
    "اسينكابي_3_موديلس_معلومات_كونتاكت": "asyncapi3.models.info.Contact",
    "اسينكابي_3_موديلس_معلومات_ليسينس": "asyncapi3.models.info.License",
    "اسينكابي_3_موديلس_معلومات_معلومات": "asyncapi3.models.info.Info",
    "اسينكابي_3_موديلس_ميساج_ميساج": "asyncapi3.models.message.Message",
    "اسينكابي_3_موديلس_ميساج_ميساج_تريت": "asyncapi3.models.message.MessageTrait",
    "اسينكابي_3_موديلس_ميساج_ميساج_يكسامبل": "asyncapi3.models.message.MessageExample",
    "اسينكابي_3_موديلس_ميساج_ميساج_يكسامبل_فاليدات_هيديرس_ور_بيلود": "asyncapi3.models.message.MessageExample.validate_headers_or_payload",
    "اسينكابي_3_موديلس_ميساج_ميساجيس": "asyncapi3.models.message.Messages",
    "اسينكابي_3_موديلس_هيلبيرس_هل_نول": "asyncapi3.models.helpers.is_null",
    "اسينكابي_3_موديلس_هيلبيرس_يميل_نص": "asyncapi3.models.helpers.EmailStr",
    "اسينكابي_3_موديلس_وبيراتيون_وبيراتيون": "asyncapi3.models.operation.Operation",
    "اسينكابي_3_موديلس_وبيراتيون_وبيراتيون_تريت": "asyncapi3.models.operation.OperationTrait",
    "اسينكابي_3_موديلس_وبيراتيون_وبيراتيون_ريبلي": "asyncapi3.models.operation.OperationReply",
    "اسينكابي_3_موديلس_وبيراتيون_وبيراتيون_ريبلي_ادريس": "asyncapi3.models.operation.OperationReplyAddress",
    "اسينكابي_3_موديلس_وبيراتيون_وبيراتيونس": "asyncapi3.models.operation.Operations",
}

ASYNCAPI3_CONSTS = {
}

IMPORT_MODULES = ['asyncapi3', 'asyncapi3.models.asyncapi', 'asyncapi3.models.base', 'asyncapi3.models.base_models', 'asyncapi3.models.bindings.amqp', 'asyncapi3.models.bindings.amqp1', 'asyncapi3.models.bindings.anypointmq', 'asyncapi3.models.bindings.core', 'asyncapi3.models.bindings.googlepubsub', 'asyncapi3.models.bindings.http', 'asyncapi3.models.bindings.ibmmq', 'asyncapi3.models.bindings.jms', 'asyncapi3.models.bindings.kafka', 'asyncapi3.models.bindings.mercure', 'asyncapi3.models.bindings.mqtt', 'asyncapi3.models.bindings.mqtt5', 'asyncapi3.models.bindings.nats', 'asyncapi3.models.bindings.pulsar', 'asyncapi3.models.bindings.redis', 'asyncapi3.models.bindings.sns', 'asyncapi3.models.bindings.solace', 'asyncapi3.models.bindings.sqs', 'asyncapi3.models.bindings.stomp', 'asyncapi3.models.bindings.websockets', 'asyncapi3.models.channel', 'asyncapi3.models.components', 'asyncapi3.models.helpers', 'asyncapi3.models.info', 'asyncapi3.models.message', 'asyncapi3.models.operation', 'asyncapi3.models.schema', 'asyncapi3.models.security', 'asyncapi3.models.server']
IMPORT_CHECK = r"(?<![\w.])(?:asyncapi3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNCAPI3_HELP = [
    "# asyncapi3 - مكتبة asyncapi3 للغة APL",
]

_ASYNCAPI3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asyncapi3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNCAPI3_CONSTS:
        return ASYNCAPI3_CONSTS[word]
    if word in ASYNCAPI3_FUNCS:
        return ASYNCAPI3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNCAPI3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNCAPI3_TOKEN.sub(_asyncapi3_replace, text)

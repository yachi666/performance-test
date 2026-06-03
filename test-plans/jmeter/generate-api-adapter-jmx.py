#!/usr/bin/env python3
"""Generate standard-plugin-free JMeter plans for api-adapter."""

from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parent
API_ID = "api-adapter"


TESTS = {
    "baseline": [
        ("baseline", "baseline_threads", "baseline_ramp_up_seconds", "baseline_hold_seconds", "0", "baseline_target_rps"),
    ],
    "load": [
        ("load", "load_threads", "load_ramp_up_seconds", "load_hold_seconds", "0", "load_target_rps"),
    ],
    "capacity": [
        ("capacity_step_1", "capacity_step1_threads", "capacity_step1_ramp_up_seconds", "capacity_step_hold_seconds", "0", "capacity_step1_target_rps"),
        ("capacity_step_2", "capacity_step2_threads", "capacity_step_ramp_up_seconds", "capacity_step_hold_seconds", "capacity_step2_delay_seconds", "capacity_step2_target_rps"),
        ("capacity_step_3", "capacity_step3_threads", "capacity_step_ramp_up_seconds", "capacity_step_hold_seconds", "capacity_step3_delay_seconds", "capacity_step3_target_rps"),
        ("capacity_step_4", "capacity_step4_threads", "capacity_step_ramp_up_seconds", "capacity_step_hold_seconds", "capacity_step4_delay_seconds", "capacity_step4_target_rps"),
        ("capacity_step_5", "capacity_step5_threads", "capacity_step_ramp_up_seconds", "capacity_step_hold_seconds", "capacity_step5_delay_seconds", "capacity_step5_target_rps"),
    ],
    "stress": [
        ("stress_warmup", "stress_warmup_threads", "stress_warmup_ramp_up_seconds", "stress_warmup_hold_seconds", "0", "stress_warmup_target_rps"),
        ("stress_overload_1", "stress_step1_threads", "stress_step_ramp_up_seconds", "stress_step_hold_seconds", "stress_step1_delay_seconds", "stress_step1_target_rps"),
        ("stress_overload_2", "stress_step2_threads", "stress_step_ramp_up_seconds", "stress_step_hold_seconds", "stress_step2_delay_seconds", "stress_step2_target_rps"),
        ("stress_overload_3", "stress_step3_threads", "stress_step_ramp_up_seconds", "stress_step_hold_seconds", "stress_step3_delay_seconds", "stress_step3_target_rps"),
    ],
    "spike": [
        ("spike_warmup", "spike_warmup_threads", "spike_warmup_ramp_up_seconds", "spike_warmup_hold_seconds", "0", "spike_warmup_target_rps"),
        ("spike_peak", "spike_peak_threads", "spike_peak_ramp_up_seconds", "spike_peak_hold_seconds", "spike_peak_delay_seconds", "spike_peak_target_rps"),
        ("spike_recovery", "spike_recovery_threads", "spike_recovery_ramp_up_seconds", "spike_recovery_hold_seconds", "spike_recovery_delay_seconds", "spike_recovery_target_rps"),
    ],
    "soak": [
        ("soak", "soak_threads", "soak_ramp_up_seconds", "soak_hold_seconds", "0", "soak_target_rps"),
    ],
    "breakpoint": [
        ("breakpoint_step_1", "breakpoint_step1_threads", "breakpoint_step_ramp_up_seconds", "breakpoint_step_hold_seconds", "0", "breakpoint_step1_target_rps"),
        ("breakpoint_step_2", "breakpoint_step2_threads", "breakpoint_step_ramp_up_seconds", "breakpoint_step_hold_seconds", "breakpoint_step2_delay_seconds", "breakpoint_step2_target_rps"),
        ("breakpoint_step_3", "breakpoint_step3_threads", "breakpoint_step_ramp_up_seconds", "breakpoint_step_hold_seconds", "breakpoint_step3_delay_seconds", "breakpoint_step3_target_rps"),
        ("breakpoint_step_4", "breakpoint_step4_threads", "breakpoint_step_ramp_up_seconds", "breakpoint_step_hold_seconds", "breakpoint_step4_delay_seconds", "breakpoint_step4_target_rps"),
        ("breakpoint_step_5", "breakpoint_step5_threads", "breakpoint_step_ramp_up_seconds", "breakpoint_step_hold_seconds", "breakpoint_step5_delay_seconds", "breakpoint_step5_target_rps"),
        ("breakpoint_step_6", "breakpoint_step6_threads", "breakpoint_step_ramp_up_seconds", "breakpoint_step_hold_seconds", "breakpoint_step6_delay_seconds", "breakpoint_step6_target_rps"),
    ],
    "recovery": [
        ("recovery_baseline", "recovery_baseline_threads", "recovery_baseline_ramp_up_seconds", "recovery_baseline_hold_seconds", "0", "recovery_baseline_target_rps"),
        ("recovery_overload", "recovery_overload_threads", "recovery_overload_ramp_up_seconds", "recovery_overload_hold_seconds", "recovery_overload_delay_seconds", "recovery_overload_target_rps"),
        ("recovery_observation", "recovery_observation_threads", "recovery_observation_ramp_up_seconds", "recovery_observation_hold_seconds", "recovery_observation_delay_seconds", "recovery_observation_target_rps"),
    ],
    "scalability": [
        ("scalability", "scalability_threads", "scalability_ramp_up_seconds", "scalability_hold_seconds", "0", "scalability_target_rps"),
    ],
}


def prop(name: str, default: str) -> str:
    return "${__P(" + name + "," + default + ")}"


def bool_prop(name: str, default: str = "true") -> str:
    return prop(name, default)


def collection_prop(name: str, value: str) -> str:
    return f'<stringProp name="{name}">{escape(value)}</stringProp>'


def element_prop(name: str, element_type: str, inner: str, **attrs: str) -> str:
    attrs_text = " ".join(f'{key}="{escape(value)}"' for key, value in attrs.items())
    if attrs_text:
        attrs_text = " " + attrs_text
    return f'<elementProp name="{escape(name)}" elementType="{escape(element_type)}"{attrs_text}>{inner}</elementProp>'


def bool_xml(name: str, value: str) -> str:
    return f'<boolProp name="{name}">{value}</boolProp>'


def thread_group(test_type: str, stage: tuple[str, str, str, str, str, str]) -> str:
    stage_id, threads_key, ramp_key, hold_key, delay_key, rps_key = stage
    label = f"{API_ID} {test_type} {stage_id}".replace("_", "-")
    duration = "${__groovy(" + prop(ramp_key, "60") + " + " + prop(hold_key, "300") + ")}"
    return f"""
<ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="{escape(label)}" enabled="true">
  {collection_prop("ThreadGroup.on_sample_error", prop("on_sample_error", "continue"))}
  {element_prop("ThreadGroup.main_controller", "LoopController", bool_xml("LoopController.continue_forever", "false") + collection_prop("LoopController.loops", "-1"), guiclass="LoopControlPanel", testclass="LoopController", testname="Loop Controller", enabled="true")}
  {collection_prop("ThreadGroup.num_threads", prop(threads_key, "1"))}
  {collection_prop("ThreadGroup.ramp_time", prop(ramp_key, "60"))}
  {bool_xml("ThreadGroup.scheduler", "true")}
  {collection_prop("ThreadGroup.duration", duration)}
  {collection_prop("ThreadGroup.delay", delay_key if delay_key.isdigit() else prop(delay_key, "0"))}
  {bool_xml("ThreadGroup.same_user_on_next_iteration", "true")}
</ThreadGroup>
<hashTree>
  <ConstantThroughputTimer guiclass="TestBeanGUI" testclass="ConstantThroughputTimer" testname="Target RPS - {escape(stage_id)}" enabled="true">
    {collection_prop("throughput", "${__groovy(" + prop(rps_key, "1") + " * 60)}")}
    <intProp name="calcMode">1</intProp>
  </ConstantThroughputTimer>
  <hashTree/>
  {http_sampler(test_type, stage_id)}
</hashTree>"""


def http_sampler(test_type: str, stage_id: str) -> str:
    return f"""
<HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="HTTP {escape(prop("api_method", "POST"))} {escape(prop("api_path", "/TODO"))}" enabled="true">
  {collection_prop("HTTPSampler.domain", "")}
  {collection_prop("HTTPSampler.port", "")}
  {collection_prop("HTTPSampler.protocol", "")}
  {collection_prop("HTTPSampler.contentEncoding", "UTF-8")}
  {collection_prop("HTTPSampler.path", prop("api_path", "/TODO"))}
  {collection_prop("HTTPSampler.method", prop("api_method", "POST"))}
  {bool_xml("HTTPSampler.follow_redirects", "true")}
  {bool_xml("HTTPSampler.auto_redirects", "false")}
  {bool_xml("HTTPSampler.use_keepalive", "true")}
  {bool_xml("HTTPSampler.DO_MULTIPART_POST", "false")}
  {bool_xml("HTTPSampler.postBodyRaw", "true")}
  {collection_prop("HTTPSampler.connect_timeout", prop("connect_timeout_ms", "5000"))}
  {collection_prop("HTTPSampler.response_timeout", prop("response_timeout_ms", "30000"))}
  <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
    <collectionProp name="Arguments.arguments">
      <elementProp name="" elementType="HTTPArgument">
        <boolProp name="HTTPArgument.always_encode">false</boolProp>
        {collection_prop("Argument.value", "${__FileToString(${payload_file},UTF-8,)}")}
        {collection_prop("Argument.metadata", "=")}
      </elementProp>
    </collectionProp>
  </elementProp>
</HTTPSamplerProxy>
<hashTree>
  <JSR223PreProcessor guiclass="TestBeanGUI" testclass="JSR223PreProcessor" testname="Build correlation and optional headers" enabled="true">
    {collection_prop("scriptLanguage", "groovy")}
    {collection_prop("script", "vars.put('correlation_id', vars.get('request_id') + '-' + System.nanoTime())")}
  </JSR223PreProcessor>
  <hashTree/>
  <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="HTTP status assertion" enabled="true">
    <collectionProp name="Asserion.test_strings">
      {collection_prop("200", prop("expected_status_regex", "2\\\\d\\\\d"))}
    </collectionProp>
    {collection_prop("Assertion.custom_message", "Unexpected HTTP status")}
    {collection_prop("Assertion.test_field", "Assertion.response_code")}
    <boolProp name="Assertion.assume_success">false</boolProp>
    <intProp name="Assertion.test_type">2</intProp>
  </ResponseAssertion>
  <hashTree/>
  <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Response body assertion" enabled="false">
    <collectionProp name="Asserion.test_strings">
      {collection_prop("body_pattern", prop("expected_body_regex", ".*"))}
    </collectionProp>
    {collection_prop("Assertion.custom_message", "Response body did not match expected pattern")}
    {collection_prop("Assertion.test_field", "Assertion.response_data")}
    <boolProp name="Assertion.assume_success">false</boolProp>
    <intProp name="Assertion.test_type">2</intProp>
  </ResponseAssertion>
  <hashTree/>
</hashTree>"""


def jmx(test_type: str, stages: list[tuple[str, str, str, str, str, str]]) -> str:
    groups = "\n".join(thread_group(test_type, stage) for stage in stages)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<jmeterTestPlan version="1.2" properties="5.0" jmeter="5.6.3">
  <hashTree>
    <TestPlan guiclass="TestPlanGui" testclass="TestPlan" testname="{API_ID} {test_type} test plan" enabled="true">
      {collection_prop("TestPlan.comments", "Generated JMeter plan. Configure environment and load profile through test-plans/config/*.properties.")}
      {bool_xml("TestPlan.functional_mode", "false")}
      {bool_xml("TestPlan.serialize_threadgroups", "false")}
      <elementProp name="TestPlan.user_defined_variables" elementType="Arguments" guiclass="ArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
        <collectionProp name="Arguments.arguments"/>
      </elementProp>
    </TestPlan>
    <hashTree>
      <Arguments guiclass="ArgumentsPanel" testclass="Arguments" testname="Runtime Variables" enabled="true">
        <collectionProp name="Arguments.arguments">
          {argument("api_id", prop("api_id", API_ID))}
          {argument("test_type", prop("test_type", test_type))}
          {argument("run_id", prop("run_id", "local-run"))}
        </collectionProp>
      </Arguments>
      <hashTree/>
      <ConfigTestElement guiclass="HttpDefaultsGui" testclass="ConfigTestElement" testname="HTTP Request Defaults" enabled="true">
        {collection_prop("HTTPSampler.domain", prop("api_host", "localhost"))}
        {collection_prop("HTTPSampler.port", prop("api_port", "80"))}
        {collection_prop("HTTPSampler.protocol", prop("api_protocol", "http"))}
        {collection_prop("HTTPSampler.contentEncoding", "UTF-8")}
        {collection_prop("HTTPSampler.concurrentPool", prop("http_connection_pool", "6"))}
      </ConfigTestElement>
      <hashTree/>
      <HeaderManager guiclass="HeaderPanel" testclass="HeaderManager" testname="HTTP Headers" enabled="true">
        <collectionProp name="HeaderManager.headers">
          {header("Accept", prop("accept_header", "application/json"))}
          {header("Content-Type", prop("content_type", "application/json"))}
          {header("X-Correlation-ID", "${correlation_id}")}
        </collectionProp>
      </HeaderManager>
      <hashTree/>
      <CSVDataSet guiclass="TestBeanGUI" testclass="CSVDataSet" testname="API Data CSV" enabled="true">
        {collection_prop("filename", prop("csv_data_file", "test-plans/data/api-adapter/api-adapter-data.csv"))}
        {collection_prop("fileEncoding", "UTF-8")}
        {collection_prop("variableNames", "request_id,payload_file")}
        {bool_xml("ignoreFirstLine", "true")}
        {collection_prop("delimiter", ",")}
        {bool_xml("quotedData", "false")}
        {bool_xml("recycle", "true")}
        {bool_xml("stopThread", "false")}
        {collection_prop("shareMode", "shareMode.all")}
      </CSVDataSet>
      <hashTree/>
      {groups}
      <ResultCollector guiclass="SimpleDataWriter" testclass="ResultCollector" testname="Simple Data Writer" enabled="true">
        <boolProp name="ResultCollector.error_logging">false</boolProp>
        <objProp>
          <name>saveConfig</name>
          <value class="SampleSaveConfiguration">
            <time>true</time><latency>true</latency><timestamp>true</timestamp><success>true</success>
            <label>true</label><code>true</code><message>true</message><threadName>true</threadName>
            <dataType>true</dataType><encoding>false</encoding><assertions>true</assertions>
            <subresults>false</subresults><responseData>false</responseData><samplerData>false</samplerData>
            <xml>false</xml><fieldNames>true</fieldNames><responseHeaders>false</responseHeaders>
            <requestHeaders>false</requestHeaders><responseDataOnError>false</responseDataOnError>
            <saveAssertionResultsFailureMessage>true</saveAssertionResultsFailureMessage>
            <assertionsResultsToSave>0</assertionsResultsToSave><bytes>true</bytes><sentBytes>true</sentBytes>
            <url>true</url><threadCounts>true</threadCounts><idleTime>true</idleTime><connectTime>true</connectTime>
          </value>
        </objProp>
        {collection_prop("filename", "")}
      </ResultCollector>
      <hashTree/>
    </hashTree>
  </hashTree>
</jmeterTestPlan>
"""


def argument(name: str, value: str) -> str:
    return element_prop(
        name,
        "Argument",
        collection_prop("Argument.name", name) + collection_prop("Argument.value", value) + collection_prop("Argument.metadata", "="),
    )


def header(name: str, value: str) -> str:
    return element_prop(name, "Header", collection_prop("Header.name", name) + collection_prop("Header.value", value))


def main() -> None:
    for test_type, stages in TESTS.items():
        path = ROOT / f"{API_ID}-{test_type}-test.jmx"
        path.write_text(jmx(test_type, stages), encoding="utf-8")
        print(path)


if __name__ == "__main__":
    main()

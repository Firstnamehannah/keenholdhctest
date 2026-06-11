/*
A KBase module: keenholdhcTEST
This sample module contains one small method that filters contigs.
*/

module keenholdhcTEST {
    typedef structure {
        string report_name;
        string report_ref;
    } ReportResults;

    /*
        This example function accepts any number of parameters and returns results in a KBaseReport
    */
    funcdef run_keenholdhcTEST(mapping<string,UnspecifiedObject> params) returns (ReportResults output) authentication required;

};

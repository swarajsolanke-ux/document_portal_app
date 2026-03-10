# tests/test_unit_cases.py

import pytest
from fastapi.testclient import TestClient
from api.main import app   # or your FastAPI entrypoint
import uvicorn 
import warnings
import pandas as pd 
import patch
from unittest.mock import MagicMock, patch
client = TestClient(app)

def test_home():
    warnings.warn(UserWarning('api is working'))
    response = client.get("/")
    assert response.status_code == 200
    assert "Document Portal" in response.text

def analyze_test():
    warnings.warn(UserWarning("analyze endpoint is working"))
    response=client.post("/analyze",headers={"accept:application/json","Content-Type: multipart/form-data"})
    assert response.status_code == 200
    assert response.json()=={
    "detail":"sucessfully analyzed pdf"
    }

def compare_test():
    warnings.warn(UserWarning("compare endpoint is working"))
    response=client.post('/compare')
    assert response.status_code==200
    assert response.json()=={
                
    }

@pytest.fixture
def sample_pdf1():
    return "data/document_analysis/session_20260306_183621_4aee6024/22Understandingclimatechange.pdf"


@pytest.fixture
def sample_pdf2():
    return "data/document_analysis/session_20260309_162643_9fca29cf/AI-Assignment.pdf"


@pytest.fixture
def mock_dataframe():
    data={
        "field": ["header1", "header2", "content"],
        "reference": ["Ref Header 1", "Ref Header 2", "Ref content"],
        "actual": ["Act Header 1", "Act Header 2", "Act content"],
        "similarity": [0.95, 0.88, 0.92]
    }
    return pd.dataFrame(data)



@pytest.fixture
def test_compare(sample_pdf1, sample_pdf2):
    warnings.warn(UserWarning("compare endpoint"))
    with patch('api.main.DocumentComparator') as MockDocComp, \
         patch('api.main.FastAPIFileAdapter') as MockAdapter, \
         patch('api.main.DocumentComparatorLLM') as MockLLMComp:
        
        # Setup DocumentComparator mocks
        mock_dc = MockDocComp.return_value
        mock_dc.session_id = "test-session-123"
        mock_dc.save_uploaded_files.return_value = ("/tmp/ref.pdf", "/tmp/act.pdf")
        mock_dc.combine_documents.return_value = "Combined ref and actual document text"
        
        # Setup DocumentComparatorLLM mock
        mock_llm_comp = MockLLMComp.return_value
        mock_llm_comp.compare_documents.return_value = mock_dataframe
        
        # Upload two test PDFs
        with open(sample_pdf1, "rb") as ref_file, \
             open(sample_pdf2, "rb") as act_file:
            
            response = client.post(
                "/compare",
                files={
                    "reference": ("reference.pdf", ref_file, "application/pdf"),
                    "actual": ("actual.pdf", act_file, "application/pdf")
                }
            )
        
        # Assertions
        assert response.status_code == 200
        data = response.json()
        
        assert "rows" in data
        assert "session_id" in data
        assert data["session_id"] == "test-session-123"
        assert len(data["rows"]) == len(mock_dataframe)
        assert data["rows"][0]["field"] == "header1"
        
        # Verify method calls
        mock_dc.save_uploaded_files.assert_called_once()
        mock_dc.combine_documents.assert_called_once()
        mock_llm_comp.compare_documents.assert_called_once_with("Combined ref and actual document text")





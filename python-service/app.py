import os
import io
from flask import Flask, request, jsonify, send_file, Response
from werkzeug.exceptions import NotFound, InternalServerError
from services.api_client import NodeAPIClient
from services.pdf_generator import StudentReportGenerator
from config import Config


app = Flask(__name__)
Config.ensure_pdf_dir()

api_client = NodeAPIClient()
pdf_generator = StudentReportGenerator()


@app.route('/api/v1/students/<int:student_id>/report', methods=['GET'])
def generate_student_report(student_id):
    """
    Generate PDF report for a student
    Endpoint: GET /api/v1/students/:id/report
    """
    try:
        # Fetch student data from Node.js API
        student_data = api_client.get_student_by_id(student_id)
        
        if student_data is None:
            return jsonify({
                'error': 'Student not found',
                'message': f'Student with ID {student_id} does not exist'
            }), 404
        
        # Generate PDF in memory
        pdf_buffer = io.BytesIO()
        
        # Create a temporary file path for PDF generation
        temp_filename = f"student_report_{student_id}_{os.getpid()}.pdf"
        temp_path = os.path.join(Config.PDF_OUTPUT_DIR, temp_filename)
        
        # Generate PDF
        success = pdf_generator.generate_report(student_data, temp_path)
        
        if not success:
            return jsonify({
                'error': 'PDF generation failed',
                'message': 'Unable to generate PDF report'
            }), 500
        
        # Read the generated PDF
        with open(temp_path, 'rb') as f:
            pdf_data = f.read()
        
        # Clean up temporary file
        try:
            os.remove(temp_path)
        except:
            pass
        
        # Create response with PDF
        response = Response(
            pdf_data,
            mimetype='application/pdf',
            headers={
                'Content-Disposition': f'attachment; filename=student_report_{student_id}.pdf',
                'Content-Length': len(pdf_data)
            }
        )
        
        return response
        
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/v1/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    node_api_status = api_client.health_check()
    
    return jsonify({
        'status': 'healthy',
        'node_api_connection': node_api_status,
        'service': 'PDF Report Generation Microservice'
    })


@app.route('/api/v1/students/<int:student_id>', methods=['GET'])
def get_student_info(student_id):
    """
    Proxy endpoint to fetch student data from Node.js API
    Useful for testing API connectivity
    """
    try:
        student_data = api_client.get_student_by_id(student_id)
        
        if student_data is None:
            return jsonify({
                'error': 'Student not found',
                'message': f'Student with ID {student_id} does not exist'
            }), 404
        
        return jsonify({
            'success': True,
            'data': student_data
        })
        
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Not found',
        'message': 'The requested endpoint does not exist'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500


if __name__ == '__main__':
    print("Starting PDF Report Generation Microservice...")
    print(f"Node.js API URL: {Config.NODE_API_BASE_URL}")
    print(f"PDF Output Directory: {Config.PDF_OUTPUT_DIR}")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )

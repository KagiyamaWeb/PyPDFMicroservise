# PDF Report Generation Microservice

A Python Flask microservice that generates PDF reports for students by consuming data from the existing Node.js backend API.

## Features

- **API Integration**: Fetches student data from Node.js backend `/api/v1/students/:id` endpoint
- **PDF Generation**: Creates professional student reports with comprehensive information
- **RESTful Endpoint**: Provides `GET /api/v1/students/:id/report` endpoint
- **Error Handling**: Robust error handling and validation
- **Health Checks**: Built-in health check endpoints

## Project Structure

```
python-service/
├── app.py                 # Main Flask application
├── requirements.txt        # Python dependencies
├── config.py             # Configuration settings
├── .env.example          # Environment variables template
├── services/
│   ├── __init__.py
│   ├── api_client.py     # Node.js API integration
│   └── pdf_generator.py  # PDF report generation
├── reports/              # Generated PDF output directory
└── README.md            # This file
```

## Prerequisites

- Python 3.8+
- Node.js backend running (with PostgreSQL database)
- pip (Python package manager)

## Setup Instructions

### 1. Install Dependencies

```bash
cd python-service
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy the environment template and configure:

```bash
cp .env.example .env
```

Edit `.env` file with your configuration:

```env
# Node.js Backend Configuration
NODE_API_BASE_URL=http://localhost:3000
NODE_API_TOKEN=your_api_token_here

# PDF Configuration
PDF_OUTPUT_DIR=./reports
```

### 3. Start the Node.js Backend

Make sure your Node.js backend is running:

```bash
cd ../backend
npm start
```

The backend should be accessible at `http://localhost:3000`

### 4. Run the Python Microservice

```bash
python app.py
```

The service will start on `http://localhost:5000`

## API Endpoints

### Generate Student Report

**Endpoint**: `GET /api/v1/students/:id/report`

**Description**: Generates and downloads a PDF report for the specified student

**Parameters**:
- `id` (path): Student ID

**Response**: PDF file download

**Example**:
```bash
curl -X GET http://localhost:5000/api/v1/students/1/report
```

### Get Student Information

**Endpoint**: `GET /api/v1/students/:id`

**Description**: Fetches student data from Node.js API (proxy endpoint)

**Parameters**:
- `id` (path): Student ID

**Response**: JSON with student data

**Example**:
```bash
curl -X GET http://localhost:5000/api/v1/students/1
```

### Health Check

**Endpoint**: `GET /api/v1/health`

**Description**: Checks service health and Node.js API connectivity

**Response**: JSON with health status

**Example**:
```bash
curl -X GET http://localhost:5000/api/v1/health
```

## PDF Report Contents

The generated PDF report includes:

### Basic Information
- Student ID
- Name
- Email
- Status (Active/Inactive)
- Email Verification Status

### Academic Information
- Class
- Section
- Roll Number
- Admission Date
- Gender
- Date of Birth
- Phone Number

### Personal Information
- Qualification
- Current Address
- Permanent Address

### Family Contacts
- Father Name & Phone
- Mother Name & Phone
- Guardian Name & Phone
- Emergency Contact

## Error Handling

The service provides comprehensive error handling:

- **404 Not Found**: Student doesn't exist
- **500 Internal Server Error**: PDF generation or API connection issues
- **Connection Errors**: When Node.js API is unavailable

## Development

### Running in Debug Mode

The application runs in debug mode by default. To disable debug mode:

```python
# In app.py, change:
app.run(host='0.0.0.0', port=5000, debug=False)
```

### Customizing PDF Templates

To modify the PDF report layout, edit `services/pdf_generator.py`:

- Adjust styles in `_setup_custom_styles()`
- Modify table formatting in `_create_info_table()`
- Update report structure in `generate_report()`

### Adding New Endpoints

1. Add new routes in `app.py`
2. Implement business logic in appropriate service files
3. Update error handling as needed

## Troubleshooting

### Common Issues

1. **Connection Refused**: Ensure Node.js backend is running on the correct port
2. **Authentication Errors**: Verify `NODE_API_TOKEN` is correctly configured
3. **PDF Generation Fails**: Check that the `reports/` directory has write permissions
4. **Missing Dependencies**: Run `pip install -r requirements.txt` again

### Testing API Connectivity

Test the connection to Node.js backend:

```bash
curl -X GET http://localhost:3000/api/v1/dashboard
```

### Testing PDF Generation

Generate a test report:

```bash
curl -X GET http://localhost:5000/api/v1/students/1/report --output test_report.pdf
```

## Dependencies

- **Flask 2.3.3**: Web framework
- **requests 2.31.0**: HTTP client for API calls
- **reportlab 4.0.4**: PDF generation
- **python-dotenv 1.0.0**: Environment variable management
- **weasyprint 60.2**: Alternative PDF engine (optional)

import os
from datetime import datetime
from typing import Dict, Any
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT


class StudentReportGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom styles for the PDF report"""
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=18,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        ))
        
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceAfter=12,
            spaceBefore=20,
            textColor=colors.darkblue
        ))
        
        self.styles.add(ParagraphStyle(
            name='NormalBold',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6
        ))
    
    def _create_info_table(self, data: Dict[str, Any], title: str) -> Table:
        """Create a formatted information table"""
        table_data = [[title, '']]
        
        for key, value in data.items():
            if value is not None and value != '':
                table_data.append([f"{key}:", str(value)])
        
        table = Table(table_data, colWidths=[2*inch, 4*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        return table
    
    def generate_report(self, student_data: Dict[str, Any], output_path: str) -> bool:
        """Generate PDF report for student"""
        try:
            doc = SimpleDocTemplate(output_path, pagesize=A4,
                                  rightMargin=72, leftMargin=72,
                                  topMargin=72, bottomMargin=18)
            
            story = []
            
            # Title
            title = Paragraph("STUDENT ACADEMIC REPORT", self.styles['CustomTitle'])
            story.append(title)
            story.append(Spacer(1, 20))
            
            # Report generation date
            date_str = datetime.now().strftime("%B %d, %Y")
            story.append(Paragraph(f"Generated on: {date_str}", self.styles['Normal']))
            story.append(Spacer(1, 20))
            
            # Student Basic Information
            if student_data:
                basic_info = {
                    'Student ID': student_data.get('id', 'N/A'),
                    'Name': student_data.get('name', 'N/A'),
                    'Email': student_data.get('email', 'N/A'),
                    'Status': 'Active' if student_data.get('is_active') else 'Inactive',
                    'Email Verified': 'Yes' if student_data.get('is_email_verified') else 'No'
                }
                
                story.append(Paragraph("BASIC INFORMATION", self.styles['SectionHeader']))
                basic_table = self._create_info_table(basic_info, "Student Details")
                story.append(basic_table)
                story.append(Spacer(1, 20))
                
                # Profile Information (if available)
                profile = student_data.get('profile', {})
                if profile:
                    academic_info = {
                        'Class': profile.get('class_name', 'N/A'),
                        'Section': profile.get('section_name', 'N/A'),
                        'Roll Number': profile.get('roll', 'N/A'),
                        'Admission Date': profile.get('admission_dt', 'N/A'),
                        'Gender': profile.get('gender', 'N/A'),
                        'Date of Birth': profile.get('dob', 'N/A'),
                        'Phone': profile.get('phone', 'N/A')
                    }
                    
                    story.append(Paragraph("ACADEMIC INFORMATION", self.styles['SectionHeader']))
                    academic_table = self._create_info_table(academic_info, "Academic Details")
                    story.append(academic_table)
                    story.append(Spacer(1, 20))
                    
                    # Personal Information
                    personal_info = {
                        'Qualification': profile.get('qualification', 'N/A'),
                        'Current Address': profile.get('current_address', 'N/A'),
                        'Permanent Address': profile.get('permanent_address', 'N/A')
                    }
                    
                    story.append(Paragraph("PERSONAL INFORMATION", self.styles['SectionHeader']))
                    personal_table = self._create_info_table(personal_info, "Personal Details")
                    story.append(personal_table)
                    story.append(Spacer(1, 20))
                    
                    # Family Information
                    family_info = {
                        'Father Name': profile.get('father_name', 'N/A'),
                        'Father Phone': profile.get('father_phone', 'N/A'),
                        'Mother Name': profile.get('mother_name', 'N/A'),
                        'Mother Phone': profile.get('mother_phone', 'N/A'),
                        'Guardian Name': profile.get('guardian_name', 'N/A'),
                        'Guardian Phone': profile.get('guardian_phone', 'N/A'),
                        'Emergency Phone': profile.get('emergency_phone', 'N/A')
                    }
                    
                    story.append(Paragraph("FAMILY CONTACTS", self.styles['SectionHeader']))
                    family_table = self._create_info_table(family_info, "Family Details")
                    story.append(family_table)
            
            # Footer
            story.append(Spacer(1, 30))
            footer = Paragraph("This is a computer-generated report and does not require a signature.", 
                             self.styles['Normal'])
            story.append(footer)
            
            doc.build(story)
            return True
            
        except Exception as e:
            print(f"Error generating PDF: {e}")
            return False
